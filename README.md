# Photo-organizer

사진 폴더 자동 정리기입니다. 사진이 잔뜩 든 폴더를 넣으면 흐린 사진, 너무 어두운 사진, 거의 똑같은 중복 사진을 먼저 골라내고, 나머지 사진은 AI(CLIP)가 음식, 풍경, 인물, 동물, 문서로 분류해서 카테고리별 폴더에 복사해 줍니다.

휴대폰이나 카메라로 찍은 사진은 금방 수백 장, 수천 장이 쌓입니다. 그 안에는 초점이 나간 사진, 너무 어둡게 나온 사진, 연속 촬영으로 생긴 비슷한 사진이 많이 섞여 있고, 이걸 사람이 한 장씩 넘겨 보면서 지우고 폴더를 나누려면 시간이 오래 걸립니다. 이 프로그램은 지울 후보를 따로 모아 주고 남은 사진을 종류별로 나눠 주기 때문에, 사람은 결과 폴더만 훑어보고 정리를 끝낼 수 있습니다.

원본 사진은 옮기거나 지우지 않고 복사만 합니다. 결과가 마음에 들지 않으면 결과 폴더만 지우면 됩니다.

## 시연

`samples/`의 사진 45장을 `photos` 폴더 하나에 섞어 넣고 실제로 실행한 화면입니다.

**1. 정리 전:** 여러 종류의 사진과 흐린 사진, 어두운 사진, 중복 사진이 한 폴더에 섞여 있습니다.

![정리 전 사진 폴더](docs/before.png)

**2. 실행:** `python main.py photos --output organized`를 실행하면 품질 검사, 중복 검출, AI 분류를 차례로 하고 결과를 요약해 보여 줍니다.

![실행 화면](docs/run.png)

**3. 정리 후:** 결과 폴더에 카테고리별 폴더와 `_blurry`, `_dark`, `_duplicates` 폴더, 사진별 결과를 적은 `report.csv`가 생깁니다.

![정리 후 결과 폴더](docs/after.png)

`_duplicates` 폴더에는 다른 사진과 거의 똑같아서 걸러진 사진 4장이 들어갑니다.

![중복 사진 폴더](docs/after_duplicates.png)

## 동작 방식

사진 한 장마다 아래 순서로 검사하고, 처음 걸리는 곳의 폴더로 복사합니다.

| 순서 | 검사 | 기준 | 보내는 폴더 |
|---|---|---|---|
| 1 | 어두운 사진 | 평균 밝기 50 미만 | `_dark` |
| 2 | 흐린 사진 | 선명도 점수 20 미만 | `_blurry` |
| 3 | 중복 사진 | 해시 차이 19 이하 | `_duplicates` |
| 4 | AI 분류 | 가장 높은 점수의 라벨 | 카테고리 폴더 |

- **어두운 사진 (`quality.py`):** 사진을 흑백(그레이스케일)으로 바꾼 뒤 평균 밝기(0 ~ 255)를 잽니다.
- **흐린 사진 (`quality.py`):** 흑백 사진에 라플라시안 필터를 씌운 값의 분산을 선명도 점수로 씁니다. 초점이 나간 사진일수록 경계선이 흐려서 점수가 낮습니다.
- **중복 사진 (`duplicate.py`):** 사진을 9x8로 줄이고 옆 픽셀끼리 밝기를 비교해 64비트 해시(dHash)를 만든 뒤, 두 해시에서 다른 비트 수(해밍 거리)를 셉니다. 비슷한 사진끼리 묶어서 묶음의 첫 사진만 남기고 나머지는 `_duplicates`로 보냅니다.
- **AI 분류 (`classify.py`):** CLIP 모델(`openai/clip-vit-base-patch32`)에 `a photo of food.` 같은 문장 5개를 주고 사진과 가장 잘 맞는 라벨을 고릅니다. 점수가 0.4 미만이면 `etc`로 보냅니다.
- 어두운 사진은 선명도 점수도 낮게 나오기 때문에 어두움을 먼저 검사합니다. 흐림을 먼저 검사하면 어두운 사진 한 장(`dark/IMG_022`, 선명도 8.8)이 `_blurry`로 잘못 갑니다.
- 기준값은 `samples/` 사진 45장의 점수를 직접 재서 정했습니다. 흐린 사진의 선명도는 최대 9.6, 정상 사진은 최소 35.7이고, 어두운 사진의 밝기는 최대 39.6, 나머지는 최소 56.6입니다.
- 중복 거리 기준은 19에서 샘플의 중복 4쌍이 잡히고, 20부터는 서로 다른 사진이 묶이기 시작해서 19로 정했습니다.
- 한글이 들어간 경로도 읽을 수 있도록 이미지는 `utils.py`의 `read_image()`로 읽습니다. (`cv2.imread()`는 Windows에서 한글 경로를 못 읽습니다.)

## 사용한 패키지와 버전

Python 3.12에서 테스트했습니다.

| 패키지 | 버전 | 용도 |
|---|---|---|
| numpy | 2.5.5 | 이미지 배열 처리 |
| opencv-python | 5.1.0.95 | 이미지 읽기, 흐림과 밝기 검사, 중복 검출 |
| pillow | 13.0.0 | AI 분류용 이미지 입력 |
| torch | 2.15.0 | AI 모델 실행 |
| transformers | 5.26.0 | CLIP 모델로 사진 분류 |

## 설치 방법

1. Python 3.12를 설치합니다. (설치할 때 "Add Python to PATH" 체크)
2. 저장소를 내려받습니다.

   ```
   git clone https://github.com/sealworldking/Photo-organizer.git
   cd Photo-organizer
   ```

3. 필요한 패키지를 설치합니다.

   ```
   pip install -r requirements.txt
   ```

4. 처음 실행할 때 AI 모델(openai/clip-vit-base-patch32)이 자동으로 다운로드됩니다. 직접 받아 보니 약 1.2GB였습니다. 인터넷 연결이 필요합니다.

## 실행 방법

정리할 사진 폴더를 넣고 실행합니다. 저장소에 들어 있는 샘플 사진으로 바로 해 볼 수 있습니다.

```
python main.py samples --output organized
```

복사하지 않고 어떤 폴더로 갈지 결과만 보고 싶으면 `--dry-run`을 붙입니다.

```
python main.py samples --dry-run
```

| 옵션 | 설명 | 기본값 |
|---|---|---|
| `input` | 정리할 사진 폴더 | 필수 |
| `--output` | 결과를 저장할 폴더 | `./organized` |
| `--dry-run` | 복사하지 않고 결과만 출력 | 꺼짐 |
| `--max-distance` | 중복으로 볼 해시 차이 | `19` |

- `input` 폴더는 하위 폴더 안의 사진까지 읽습니다. 읽는 파일은 `.jpg`, `.jpeg`, `.png`, `.webp`입니다.
- `--max-distance`는 작을수록 더 똑같아야 중복으로 봅니다.

실행이 끝나면 결과 폴더가 이렇게 만들어집니다.

```
organized/
├── food/           음식
├── landscape/      풍경
├── person/         인물
├── animal/         동물
├── document/       문서
├── etc/            AI 점수가 0.4 미만이라 어디에도 확실히 속하지 않는 사진
├── _blurry/        흐린 사진
├── _dark/          너무 어두운 사진
├── _duplicates/    중복 사진
├── _unreadable/    깨져서 읽을 수 없는 파일 (있을 때만 생김)
└── report.csv      사진별 결과 요약
```

`report.csv`에는 사진마다 원래 경로, 들어간 폴더, AI 라벨과 점수, 선명도 점수, 밝기, 어떤 사진의 중복인지가 적힙니다. 엑셀에서 열어도 한글이 깨지지 않습니다.

- 결과 폴더가 입력 폴더 안에 있어도 결과 폴더의 사진은 다시 읽지 않습니다.
- 이미 정리한 결과 폴더(`report.csv`가 있는 폴더)에 다시 실행하면 사진이 겹쳐 쌓이지 않도록 멈춥니다. 다른 `--output` 폴더를 지정하거나 기존 결과 폴더를 지우고 다시 실행하면 됩니다.

## 샘플 테스트 결과

`samples/`의 45장으로 실행한 결과입니다. 폴더 이름이 정답입니다.

| 구분 | 사진 수 | 맞는 폴더로 간 사진 |
|---|---|---|
| 흐린 사진 | 5장 | 5장 |
| 어두운 사진 | 5장 | 5장 |
| 중복 사진 | 5장 | 5장 |
| 5개 카테고리 | 25장 | 25장 |
| 기타 | 5장 | 2장 |
| 전체 | 45장 | 42장 |

- **중복 사진:** 5쌍 중 4쌍을 찾아서 한 장씩 `_duplicates`로 보냈습니다. 놓친 1쌍은 문서 사진의 가장자리를 잘라낸 사진인데, 중복으로는 못 잡았지만 `document`로는 맞게 분류됐습니다.
- **5개 카테고리:** 음식, 풍경, 인물, 동물, 문서 사진은 모두 맞게 분류됐고 점수는 모두 0.87 이상이었습니다.
- **기타:** 5장 중 2장만 `etc`로 갔습니다. 집 내부 사진은 `food`(0.41)로, 의자와 탁자 사진과 자전거 신호등 사진은 `person`(0.68, 0.51)으로 잘못 분류됐습니다.

## 한계

- **후보에 없는 사진:** CLIP은 음식, 풍경, 인물, 동물, 문서 5개 중에서 가장 비슷한 것을 고르는 방식입니다. 그래서 방 안 풍경이나 물건처럼 후보에 없는 사진도 점수가 0.4를 넘으면 엉뚱한 라벨로 갑니다. 기준을 높이면 이런 사진은 `etc`로 더 잘 가지만, 정상 사진도 `etc`로 빠질 수 있습니다.
- **잘라낸 사진:** dHash는 사진 전체의 밝기 변화를 보기 때문에, 크기만 줄인 사진은 잘 잡지만 가장자리를 잘라낸 사진은 해시가 많이 달라집니다. 샘플의 잘라낸 문서 사진은 거리가 22라서 잡히지 않았습니다.
- **중복 기준의 여유:** 샘플에서는 19와 20 사이에서 결과가 바뀝니다. 다른 사진 폴더에서는 서로 다른 사진이 중복으로 묶이거나 중복을 놓칠 수 있으니, `--dry-run`으로 먼저 확인하고 `--max-distance`를 조절하는 것이 좋습니다.
- **중복 묶음에서 남는 사진:** 묶음에서 파일 이름 순서로 첫 번째 사진이 남습니다. 그래서 원본 대신 크기를 줄인 사진이 남을 수도 있습니다.
- **기준값:** 흐림 20, 어두움 50, 중복 19는 샘플 45장에 맞춘 값이라, 다른 카메라나 사진에서는 조절이 필요할 수 있습니다.

## 폴더 구조

```
Photo-organizer/
├── main.py            실행 파일 (검사, 분류, 폴더별 복사)
├── quality.py         흐린 사진, 어두운 사진 판별
├── duplicate.py       dHash로 비슷한 사진끼리 묶기
├── classify.py        CLIP으로 사진 카테고리 판별
├── utils.py           한글 경로도 읽을 수 있는 이미지 읽기 함수
├── requirements.txt   필요한 패키지와 버전
├── samples/           테스트용 샘플 사진 45장 (폴더 이름이 정답)
└── docs/              README에 넣은 시연 이미지
```

## 팀원별 담당

| 이름 | GitHub | 담당 |
|---|---|---|
| 한유진 (조장) | [sealworldking](https://github.com/sealworldking) | 저장소 관리, 샘플 사진, `utils.py`, 시연, README |
| 신지은 | [sje071203](https://github.com/sje071203) | `classify.py` |
| 김민호 | [kmho062107](https://github.com/kmho062107) | `quality.py`, `requirements.txt` |
| 박서진 | [seojin0831](https://github.com/seojin0831) | `duplicate.py` |
| 이예원 | [ywoni](https://github.com/ywoni) | `main.py` |

- **한유진:** 저장소를 만들고 관리했습니다. 테스트용 샘플 사진 45장을 모아 정리했고, 팀원 PR을 검토해 merge했습니다. 시연 이미지와 README 전체 정리도 맡았습니다.
- **신지은:** CLIP으로 사진을 분류하는 함수를 만들고, 라벨에 `a photo of` 문장 템플릿을 적용했습니다.
- **김민호:** 흐림과 밝기 검사 함수를 만들고 샘플 사진으로 기준값을 정했습니다. 패키지 버전과 README 설치 방법도 작성했습니다.
- **박서진:** dHash로 중복 사진을 묶는 함수를 만들고, 중복 거리 기준을 바꿔 가며 실험해 19로 정했습니다.
- **이예원:** 품질 검사, 중복 검출, AI 분류를 하나로 잇는 실행 파일과 결과 폴더 복사, `report.csv` 저장을 만들었습니다.

## 참고 자료

- CLIP 모델 페이지 (Hugging Face): https://huggingface.co/openai/clip-vit-base-patch32
- CLIP 논문, Learning Transferable Visual Models From Natural Language Supervision: https://arxiv.org/abs/2103.00020
- Transformers pipeline 문서: https://huggingface.co/docs/transformers/main_classes/pipelines
- Zero-shot image classification 설명 (Hugging Face): https://huggingface.co/tasks/zero-shot-image-classification
- 라플라시안 필터란?: https://potato-ai.xyz/laplacian-image-second-derivative-ai-glossary/
- OpenCV 이미지 밝기 분포: https://velog.io/@mark0520/OpenCV-5
- OpenCV Image Gradients 튜토리얼 (Laplacian): https://docs.opencv.org/4.x/d5/d0f/tutorial_py_gradients.html
- dHash 원리, Kind of Like That: https://www.hackerfactor.com/blog/index.php?/archives/529-Kind-of-Like-That.html
- Image hashing with OpenCV and Python: https://pyimagesearch.com/2017/11/27/image-hashing-opencv-python/
- 샘플 사진 출처 Openverse: https://openverse.org

## 샘플 사진

`samples/` 폴더에 테스트용 사진 45장이 있습니다. 폴더 이름이 정답 분류이고, 폴더마다 5장씩입니다.

- 사진은 모두 [Openverse](https://openverse.org)에서 받은 CC0 또는 Public Domain 사진입니다.
- CC0 1.0과 PDM(Public Domain Mark)은 저작권자의 허락 없이 복제, 수정, 배포, 상업적 이용까지 할 수 있는 라이선스입니다. 이 프로젝트는 라이선스 조건에 맞게 사진을 테스트용으로 수정해 사용하고 저장소에 함께 올렸습니다.
- 흐린 사진, 어두운 사진, 중복 사진은 원본 사진에 OpenCV로 효과를 줘서 만들었습니다.
- 중복 사진은 같은 원본이 다른 폴더에 있습니다. `원본` 칸이 그 사진입니다.

### 음식 (`food/`)

| 파일 | 사진 | 작가 | 라이선스 |
|---|---|---|---|
| IMG_015.jpg | [Food Recipe](https://stocksnap.io/photo/food-recipe-G8QICMKLUV) | Dana Tentis | CC0 1.0 |
| IMG_024.jpg | [Steak Asparagus](https://stocksnap.io/photo/steak-asparagus-JMJZKYXUWD) | Snapwire | CC0 1.0 |
| IMG_033.jpg | [Cake Dessert](https://stocksnap.io/photo/cake-dessert-NYBRCP91R9) | Adrianna Calvo | CC0 1.0 |
| IMG_040.jpg | [Salad Lettuce](https://stocksnap.io/photo/salad-lettuce-Z0133GNPXT) | Jeffrey Betts | CC0 1.0 |
| IMG_041.jpg | [Pizza Food](https://stocksnap.io/photo/pizza-food-R926LU1YEA) | Pawel Kadysz | CC0 1.0 |

### 풍경 (`landscape/`)

| 파일 | 사진 | 작가 | 라이선스 |
|---|---|---|---|
| IMG_014.jpg | [Beach Sea](https://stocksnap.io/photo/beach-sea-SXKEQEZFOJ) | Sergei Gussev | CC0 1.0 |
| IMG_028.jpg | [Lake Landscape](https://stocksnap.io/photo/lake-landscape-XDKGOZGXVY) | Tricia Gray | CC0 1.0 |
| IMG_032.jpg | [Mountain Landscape](https://stocksnap.io/photo/mountain-landscape-978C9IB8S8) | Robert Lukeman | CC0 1.0 |
| IMG_038.jpg | [Mountain Landscape](https://stocksnap.io/photo/mountain-landscape-9EMKZ5SQ2K) | Johannes Plenio | CC0 1.0 |
| IMG_044.jpg | [Green Grass](https://stocksnap.io/photo/green-grass-T1VA15FJXL) | Lili Popper | CC0 1.0 |

### 인물 (`person/`)

| 파일 | 사진 | 작가 | 라이선스 |
|---|---|---|---|
| IMG_003.jpg | [Woman Portrait](https://stocksnap.io/photo/woman-portrait-JDUWJJCPRQ) | Semina Psichogiopoulou | CC0 1.0 |
| IMG_005.jpg | [Young woman portrait](https://www.flickr.com/photos/186236561@N02/49618048296) | sandro349 | CC0 1.0 |
| IMG_007.jpg | [Woman portrait](https://www.flickr.com/photos/186236561@N02/51576732937) | sandro349 | CC0 1.0 |
| IMG_018.jpg | [Man Portrait](https://stocksnap.io/photo/man-portrait-ZTNVVRFBWS) | Matt Moloney | CC0 1.0 |
| IMG_034.jpg | [Thinner Man Portrait - Nick](https://www.flickr.com/photos/28826830@N00/54781687665) | exit78 | CC0 1.0 |

### 동물 (`animal/`)

| 파일 | 사진 | 작가 | 라이선스 |
|---|---|---|---|
| IMG_004.jpg | [Resting Dog, Albion Street, Rotherhithe, London](https://www.flickr.com/photos/126409951@N04/32388930117) | barry.marsh1944 | PDM |
| IMG_008.jpg | [Deer Wildlife](https://stocksnap.io/photo/deer-wildlife-YRX10M4OO9) | Jordan Whitt | CC0 1.0 |
| IMG_017.jpg | [Deer Wildlife](https://stocksnap.io/photo/deer-wildlife-8HMO00D1ZE) | Robert Katzki | CC0 1.0 |
| IMG_023.jpg | [SAMO Horse](https://www.flickr.com/photos/38729417@N06/51985000741) | Santa Monica Mountains National Recreation Area | PDM |
| IMG_026.jpg | [one of our regular American Oysercatcher breeding birds, roosting on South Point](https://www.flickr.com/photos/106602675@N05/52045024851) | CapeHatterasNPS | PDM |

### 문서 (`document/`)

| 파일 | 사진 | 작가 | 라이선스 |
|---|---|---|---|
| IMG_001.jpg | [John P. Devney Receipt](https://www.flickr.com/photos/115892967@N03/51363038002) | Ashtabula Archive | PDM |
| IMG_009.jpg | [Old Letter](https://stocksnap.io/photo/old-letter-GRBHA41KW7) | Vintage RS | CC0 1.0 |
| IMG_020.jpg | [Receipts John Williams, White Hill](https://www.rawpixel.com/image/9201145/image-vintage-public-domain-white) | - | CC0 1.0 |
| IMG_037.jpg | [Dictionary Page](https://stocksnap.io/photo/dictionary-page-SWGUFUNFCX) | Words as Pictures | CC0 1.0 |
| IMG_045.jpg | [Free antique handwritten letter image](https://www.rawpixel.com/image/5904133/photo-image-public-domain-letter-free) | - | CC0 1.0 |

### 기타 (`etc/`)

| 파일 | 사진 | 작가 | 라이선스 |
|---|---|---|---|
| IMG_013.jpg | [Radon AGAT Tantal Novoexport RAF-2203/2909 Soviet Union Moscow Olympics Game Bicycle transport van](https://www.flickr.com/photos/41518892@N03/51619483609) | orangechallenger | PDM |
| IMG_021.jpg | [Apartment Bed](https://stocksnap.io/photo/apartment-bed-EGXWIV409M) | Medhat Ayad | CC0 1.0 |
| IMG_025.jpg | [House Interior](https://stocksnap.io/photo/house-interior-APBDJIC32G) | NeONBRAND | CC0 1.0 |
| IMG_027.jpg | [Chair and Table](https://www.flickr.com/photos/40632439@N00/51863417237) | Thad Zajdowicz | CC0 1.0 |
| IMG_043.jpg | [A pair of bicycle (cyclist) traffic signals in Berlin Mitte](https://www.flickr.com/photos/15802578@N00/51709182844) | wwward0 | CC0 1.0 |

### 흐린 사진 (`blurry/`)

| 파일 | 만든 방법 | 사진 | 작가 | 라이선스 |
|---|---|---|---|---|
| IMG_002.jpg | 흔들림 효과 | [Flowers Garden](https://stocksnap.io/photo/flowers-garden-WE6XFLLXAA) | Gaetano Cessati | CC0 1.0 |
| IMG_030.jpg | 흔들림 효과 | [Flowers Garden](https://stocksnap.io/photo/flowers-garden-E4DIVBGUHS) | Brooke Cagle | CC0 1.0 |
| IMG_031.jpg | 초점 흐림 효과 | [Fruits Market](https://stocksnap.io/photo/fruits-market-66TNA0T1AA) | Jakub Kapusnak | CC0 1.0 |
| IMG_035.jpg | 흔들림 효과 | [Flower Garden](https://stocksnap.io/photo/flower-garden-BU3MUUEWMU) | Steinar Hovland | CC0 1.0 |
| IMG_039.jpg | 초점 흐림 효과 | [Boats Harbor](https://stocksnap.io/photo/boats-harbor-QIKLSBZCQH) | Bob Richards | CC0 1.0 |

### 어두운 사진 (`dark/`)

| 파일 | 만든 방법 | 사진 | 작가 | 라이선스 |
|---|---|---|---|---|
| IMG_011.jpg | 밝기 낮춤 | [Boats Harbor](https://stocksnap.io/photo/boats-harbor-IZPHMYLZU8) | JJ Skys the Limit | CC0 1.0 |
| IMG_012.jpg | 밝기 낮춤 | [Trees (Parking Lot)](https://www.flickr.com/photos/184594136@N08/54467381975) | Alabama Extension | CC0 1.0 |
| IMG_019.jpg | 밝기 낮춤 | [Fruit Market](https://stocksnap.io/photo/fruit-market-E4J3BP6ZNJ) | Daria Shevtsova | CC0 1.0 |
| IMG_022.jpg | 밝기 낮춤 | [Flowers Garden](https://stocksnap.io/photo/flowers-garden-LB6S9HXDJ2) | Ales Krivec | CC0 1.0 |
| IMG_029.jpg | 밝기 낮춤 | [Ice covered trees, parking lots](https://www.rawpixel.com/image/8728474/photo-image-light-public-domain-nature) | U.S. Forest Service (source) | CC0 1.0 |

### 중복 사진 (`duplicate/`)

| 파일 | 원본 | 만든 방법 | 사진 | 작가 | 라이선스 |
|---|---|---|---|---|---|
| IMG_006.jpg | person/IMG_034.jpg | 절반 크기로 축소 | [Thinner Man Portrait - Nick](https://www.flickr.com/photos/28826830@N00/54781687665) | exit78 | CC0 1.0 |
| IMG_010.jpg | landscape/IMG_038.jpg | 절반 크기로 축소 | [Mountain Landscape](https://stocksnap.io/photo/mountain-landscape-9EMKZ5SQ2K) | Johannes Plenio | CC0 1.0 |
| IMG_016.jpg | document/IMG_001.jpg | 가장자리 3% 잘라냄 | [John P. Devney Receipt](https://www.flickr.com/photos/115892967@N03/51363038002) | Ashtabula Archive | PDM |
| IMG_036.jpg | food/IMG_015.jpg | 살짝 회전, 이동 (연속 촬영처럼) | [Food Recipe](https://stocksnap.io/photo/food-recipe-G8QICMKLUV) | Dana Tentis | CC0 1.0 |
| IMG_042.jpg | animal/IMG_004.jpg | 살짝 회전, 이동 (연속 촬영처럼) | [Resting Dog, Albion Street, Rotherhithe, London](https://www.flickr.com/photos/126409951@N04/32388930117) | barry.marsh1944 | PDM |
