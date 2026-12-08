"""사진 폴더 자동 정리기 (Photo Organizer) - 통합 실행 파일.

실행 예:
    python main.py ./photos --output ./organized
    python main.py ./photos --output ./organized --dry-run

처리 순서: 품질 검사(어두움 먼저, 그다음 흐림) -> 중복 검출 -> AI 분류 -> 폴더별 복사
원본은 절대 옮기거나 지우지 않고 "복사"만 한다.
"""

import argparse
import csv
import shutil
import sys
from pathlib import Path

from utils import read_image          # 한글 경로 대응 이미지 읽기 (cv2.imdecode)
from quality import blur_score, brightness, is_blurry, is_dark   # 김민호
from duplicate import find_duplicates                              # 박서진
from classify import classify_image                                # 신지은

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

BLURRY_DIR = "_blurry"
DARK_DIR = "_dark"
DUPLICATE_DIR = "_duplicates"
ERROR_DIR = "_unreadable"   # 읽을 수 없는 파일 (깨진 이미지 등)

REPORT_FIELDS = [
    "filename", "source_path", "result_folder", "label",
    "class_score", "blur_score", "brightness", "duplicate_of", "note",
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="사진 폴더를 흐림/어두움/중복/AI 분류로 자동 정리합니다. (원본은 복사만 함)"
    )
    parser.add_argument("input", help="정리할 사진이 들어 있는 폴더")
    parser.add_argument("--output", default="./organized",
                        help="결과를 저장할 폴더 (기본값: ./organized)")
    parser.add_argument("--dry-run", action="store_true",
                        help="파일을 복사하지 않고 결과만 출력")
    parser.add_argument("--max-distance", type=int, default=19,
                        help="해시 차이가 이 값 이하이면 중복 사진 (기본값: 19)")
    return parser.parse_args()


def collect_images(input_dir, output_dir):
    """입력 폴더(하위 폴더 포함)의 이미지 경로 목록. 출력 폴더 안의 파일은 제외."""
    output_dir = output_dir.resolve()
    paths = []
    for p in sorted(input_dir.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        resolved = p.resolve()
        if output_dir == resolved.parent or output_dir in resolved.parents:
            continue   # 이전 실행 결과를 다시 읽지 않도록
        paths.append(p)
    return paths


def unique_destination(folder, source):
    """같은 이름의 파일이 있으면 _1, _2 ... 를 붙여서 덮어쓰기를 막는다."""
    dest = folder / source.name
    n = 1
    while dest.exists():
        dest = folder / f"{source.stem}_{n}{source.suffix}"
        n += 1
    return dest


def process(paths, args):
    """사진별 결과(dict) 리스트를 만든다. 복사는 하지 않는다."""
    results = {}   # str(path) -> row dict

    # 1) 품질 검사
    passed = []
    for p in paths:
        row = {
            "filename": p.name, "source_path": str(p), "result_folder": "",
            "label": "", "class_score": "", "blur_score": "", "brightness": "",
            "duplicate_of": "", "note": "",
        }
        results[str(p)] = row
        try:
            image = read_image(str(p))
            if image is None:
                raise ValueError("이미지를 읽을 수 없음")
            row["blur_score"] = round(float(blur_score(image)), 2)
            row["brightness"] = round(float(brightness(image)), 2)
            # 어두운 사진은 흐림 점수도 낮게 나오므로 is_dark를 먼저 검사한다.
            # 기준값은 quality.py의 기본값을 그대로 사용한다. (main.py에서 따로 넣지 않음)
            if is_dark(image):
                row["result_folder"] = DARK_DIR
            elif is_blurry(image):
                row["result_folder"] = BLURRY_DIR
            else:
                passed.append(p)
        except Exception as e:   # 한 장이 실패해도 전체는 계속 진행
            row["result_folder"] = ERROR_DIR
            row["note"] = f"읽기/검사 오류: {e}"

    # 2) 중복 검출 (품질 검사를 통과한 사진끼리)
    unique = []
    if passed:
        groups = find_duplicates([str(p) for p in passed], max_distance=args.max_distance)
        duplicate_paths = set()
        for group in groups:
            original = group[0]   # 묶음의 첫 번째는 남김
            for dup in group[1:]:
                row = results[str(dup)]
                row["result_folder"] = DUPLICATE_DIR
                row["duplicate_of"] = Path(original).name
                duplicate_paths.add(str(dup))
        unique = [p for p in passed if str(p) not in duplicate_paths]

    # 3) AI 분류
    for i, p in enumerate(unique, 1):
        row = results[str(p)]
        print(f"  [분류 {i}/{len(unique)}] {p.name}")
        try:
            label, score = classify_image(str(p))
            row["label"] = label
            row["class_score"] = round(float(score), 4)
            row["result_folder"] = label
        except Exception as e:
            row["result_folder"] = ERROR_DIR
            row["note"] = f"분류 오류: {e}"

    return [results[str(p)] for p in paths]


def copy_files(rows, output_dir):
    for row in rows:
        folder = output_dir / row["result_folder"]
        folder.mkdir(parents=True, exist_ok=True)
        source = Path(row["source_path"])
        shutil.copy2(source, unique_destination(folder, source))   # 복사만 (원본 유지)


def write_report(rows, output_dir):
    report_path = output_dir / "report.csv"
    # utf-8-sig: 엑셀에서 한글이 깨지지 않도록
    with open(report_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=REPORT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return report_path


def print_summary(rows):
    counts = {}
    for row in rows:
        counts[row["result_folder"]] = counts.get(row["result_folder"], 0) + 1
    print("\n===== 결과 요약 =====")
    for folder in sorted(counts):
        print(f"  {folder:<14} {counts[folder]}장")
    print(f"  {'합계':<14} {len(rows)}장")


def main():
    args = parse_args()
    input_dir = Path(args.input)
    output_dir = Path(args.output)

    if not input_dir.is_dir():
        print(f"오류: 입력 폴더를 찾을 수 없습니다: {input_dir}")
        sys.exit(1)

    if not args.dry_run and (output_dir / "report.csv").exists():
        print(f"오류: 결과 폴더에 이미 정리한 결과가 있습니다: {output_dir}")
        print("다른 폴더를 --output으로 지정하거나, 기존 결과 폴더를 지운 뒤 다시 실행하세요.")
        sys.exit(1)

    paths = collect_images(input_dir, output_dir)
    if not paths:
        print("처리할 이미지(.jpg .jpeg .png .webp)가 없습니다.")
        sys.exit(0)

    print(f"이미지 {len(paths)}장 발견 (입력: {input_dir})")
    rows = process(paths, args)
    print_summary(rows)

    if args.dry_run:
        print("\n[--dry-run] 파일을 복사하거나 report.csv를 만들지 않았습니다.")
        for row in rows:
            extra = f" ({row['label']} {row['class_score']})" if row["label"] else ""
            print(f"  {row['filename']} -> {row['result_folder']}{extra}")
        return

    output_dir.mkdir(parents=True, exist_ok=True)
    copy_files(rows, output_dir)
    report_path = write_report(rows, output_dir)
    print(f"\n완료! 결과 폴더: {output_dir}")
    print(f"요약 파일: {report_path}")


if __name__ == "__main__":
    main()
