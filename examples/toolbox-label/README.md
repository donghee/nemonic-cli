# 공구/부품 상자 라벨 → nemonic-cli

부품 상자에 붙일 한 줄 텍스트 라벨을 PNG로 렌더링하고 nemonic-cli로 인쇄하는 예제입니다.

## 기본 설정

| 항목 | 값 |
|---|---|
| 용지 | 78mm 롤지 |
| 라벨 크기 | 72mm × 24mm (576 × 192px, 8 dots/mm) |
| 폰트 | Noto Sans CJK KR Bold, 48pt (= 135px, 약 16.9mm) |
| 정렬 | 가로·세로 가운데 |

78mm 롤지에서 인쇄 폭은 576px(72mm)이므로 좌우에 약 3mm씩 여백이 남습니다.

## 요구

- Python 3 + Pillow (`python3 -c "import PIL"`)
- 한글 Bold 폰트 (기본값 `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc`)
- 빌드된 `nemonic-cli` (`cargo build --release --locked`)

## 사용

```sh
# 라벨 하나
NEMONIC_SERIAL=0000000000002 ./print.sh "연마줄"

# 여러 개를 연속 인쇄 (인자당 한 장)
NEMONIC_SERIAL=0000000000002 ./print.sh "연마줄" "육각렌치" "M3볼트"

# PNG만 생성 (인쇄 없음)
python3 render.py "연마줄" -o label.png
```

글자가 라벨(여백 2mm 제외)을 넘으면 경고를 출력합니다. 이때는 `--pt`를 낮추십시오.
48pt 기준 한글은 약 4자(공백 포함 시 더 적음)까지 72mm 폭에 들어갑니다.

### 환경 변수 (`print.sh`)

| 변수 | 기본값 | 설명 |
|---|---|---|
| `NEMONIC_CLI` | `../../target/release/nemonic-cli` | CLI 경로 |
| `NEMONIC_SERIAL` | (없음) | 지정 시 `--serial` 로 대상 선택 |
| `PT` | `48` | 폰트 크기(pt) |
| `HEIGHT_MM` | `24` | 라벨 높이(mm) |
| `FONT` | NotoSansCJK-Bold.ttc | 렌더 폰트 |
| `OUT_DIR` | `./out` | 생성 PNG 디렉터리 |

USB 재열거로 bus/address가 자주 바뀌므로 `NEMONIC_SERIAL` 지정이 안정적입니다.
CUPS가 USB 인터페이스를 점유하면 `Resource busy`/timeout으로 실패할 수 있습니다.

## 설계 메모

- pt → px 변환은 203dpi(8 dots/mm) 가정: `px = pt × 25.4 / 72 × 8`.
- 세로 길이는 이미지 높이로 결정됩니다 (용지별 자동 높이 맞춤 없음).
- Noto Sans CJK `.ttc`의 face index 1이 KR입니다 (`--font-index`로 변경).
- 순수 흑백 텍스트이므로 `--dither` 없이 인쇄합니다.
