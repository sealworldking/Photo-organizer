# Photo-organizer

사진 폴더를 넣으면 흐린 사진, 어두운 사진, 중복 사진을 골라내고 나머지를 AI(CLIP)로 카테고리별로 분류해 주는 프로그램입니다.

> 작성 중입니다.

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


## 사용한 패키지와 버전

Python 3.12에서 테스트했습니다.

| 패키지 | 버전 | 용도 |
|---|---|---|
| numpy | 2.5.5 | 이미지 배열 처리 |
| opencv-python | 5.1.0.95 | 이미지 읽기, 흐림·밝기 검사, 중복 검출 |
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
4. 처음 실행할 때 AI 모델(openai/clip-vit-base-patch32)이 자동으로 다운로드됩니다. 인터넷 연결이 필요합니다.
