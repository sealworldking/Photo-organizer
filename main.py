import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="사진 폴더를 품질, 중복, 카테고리별로 정리합니다.")
    parser.add_argument("input_dir", help="정리할 사진 폴더")
    parser.add_argument("--output", default="organized", help="결과를 복사할 폴더 (기본: organized)")
    parser.add_argument("--dry-run", action="store_true", help="복사하지 않고 결과만 출력")
    return parser.parse_args()

def main():
    args = parse_args()
    raise NotImplementedError

if __name__ == "__main__":
    main()
