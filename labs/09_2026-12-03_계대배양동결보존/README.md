# 실습 09 — 계대배양(subculture)과 동결 보존(cryopreservation) 시연 (2026-12-03)

> 상태: 기록 + 원리 보충 완료(12-08), 보고서 빌드 — report/ (녹음 전사본 + 영상 7개에서 12장 선별, 사진 별도 없음). 12-09 주인이 영상 18개 추가 → 원심분리기 화면·냉각 용기·−80 °C 냉동고 3장 추가, 원심분리 시간(3분) 확정
> 진행: 연구실 대학원생 두 명(외국인 진행자가 영어로 시연·설명, 한국인 대학원생이 중간중간 한국어로 보충). 8회차처럼 **시연**이다.
> 보고서: 조별 1부. 마감 **2026-12-10** (주인 확인). 별도 공지·조사 과제 없음 (주인 확인 12-08). 마지막 실습 회차.
> 8회차(해동)에서 다룬 DMEM 조성, DMSO 기본 작용, NIH/3T3·섬유아세포, 2요인 가설은 반복하지 않고 연결만 한다.
> 녹음 전사본은 영어 발음 때문에 오인식이 많았다(타밀어·힌디어 글자로 적힌 부분도 대부분 영어). 강사가 후드 유리창에 쓴 판서를 영상 프레임으로 읽어 수치를 확정했다.

## 1. 실습 목적

- `[수업]` 실험 1: 인큐베이터의 플라스크에서 세포를 떼어 새 플라스크에 나눠 심는 **계대배양(세포 유지, maintenance)**.
- `[수업]` 실험 2: 같은 방식으로 얻은 세포를 **동결 보존**해 나중에 쓸 수 있게 저장(cell stock).
- `[수업]` 세포 배양에서는 일상적인 배양 유지와 함께, 지금 키우는 배양이 망가졌을 때 다시 시작할 수 있도록 세포를 얼려 둔다.
- 판서 흐름 (사진 확인): ① FLASK WITH CELLS → TRYPSIN(ENZYME, 2–3 MIN AT 37 °C) → CELL PELLET → SUBCULTURE(SEEDING) → MAINTAIN / ② CELL STOCK → TRYPSIN → CELL PELLET + CRYOPRESERVATION MEDIA → −80 °C 24 h → LIQUID N₂

| (a) 판서: 전체 흐름 | (b) 판서: 계대 번호 |
|---|---|
| ![](images/06_board_flow.jpg) | ![](images/06_board_passage.jpg) |

## 2. 공통 주의사항

- `[수업]` 70 % 알코올로 작업대 표면과 넣을 물건을 닦고 넣는다. 영상: 장갑 낀 손으로 시약병을 티슈로 닦는 장면.
- 작업은 생물안전작업대(Class II Type A2, 8회차와 같은 장비) 안에서 했다. 사진 확인(12-09 추가 영상): 작업대 윗면 "BSC Class II Type A2".
- `[수업]` DMSO는 세포에 독성이 강할 수 있다. 피부로도 흡수되므로 다룰 때 주의 `[보충]` [R2].

| 시약병을 알코올로 닦기 |
|---|
| ![](images/01_bsc_ethanol-wipe.jpg) |

## 3. 시약 한눈에

| 시약 | 용도 | 근거 |
|---|---|---|
| 완전배지 (complete culture media) | 계대배양할 때 세포를 풀어 새 플라스크에 넣음 | 판서, 녹음 |
| PBS | 트립신 처리 전 세척 | 녹음("wash it with PBS" 추정 ❓, 전사본 힌디 글자) |
| 트립신 (trypsin) | 바닥에서 세포를 떼어 냄 | 녹음, 판서 |
| FBS | 완전배지 10 %, 동결 배지 90 % | 판서 |
| DMSO (Sigma-Aldrich 472301, 라벨) | 동결 보호제 10 % | 판서, 사진 |

**판서로 확정한 조성 (사진 확인)**

| 배지 | 성분 | 비율 | 양 |
|---|---|---|---|
| 완전배지 10 mL | FBS | 10 % | 1 mL |
| | P/S (페니실린·스트렙토마이신) | 1 % | 100 µL |
| | DMEM | 나머지 | 8.9 mL |
| 동결 배지 1 mL (cell stock용) | FBS | 90 % | 900 µL |
| | DMSO | 10 % | 100 µL |

- 계산 확인: 1 mL + 0.1 mL + 8.9 mL = 10.0 mL, 0.9 mL + 0.1 mL = 1.0 mL.
- 판서 옆에 "CRYOPROTECTANT", "PROTECT FROM SUDDEN …"이라고 적혀 있다(DMSO의 역할 설명).
- 사진 확인: DMSO 병 라벨 "472301-500ML, Dimethyl sulfoxide, ACS reagent, ≥99.9 %, Sigma-Aldrich".
- 사진 확인: 튜브 라벨 "COMPLETE M…"(완전배지).
- 8회차 배지 라벨은 DMEM/F12였다. 이번 판서에는 DMEM으로 적혀 있어 보고서에는 판서대로 DMEM으로 쓴다.

| (a) 판서: 완전배지·동결 배지 조성 | (b) DMSO 병 | (c) 완전배지 튜브 |
|---|---|---|
| ![](images/06_board_media.jpg) | ![](images/02_dmso_bottle.jpg) | ![](images/02_media_complete-tube.jpg) |

## 4. 방법과 원리

### 4-1. 왜 계대배양을 하나 / 계대 번호

**수업 설명 `[수업]`**
- 쓰고 있는 세포는 NIH/3T3. 플라스크는 T75: 75는 배양 면적이 75 cm²라는 뜻이고, T25·T175(전사본 "t2 and t15" ❓)도 있다.
- 세포주 이름과 계대 번호(passage number)를 적는다. 판서: "PASSAGE NO. 31 — 31 TIMES → P31 → SUBCULTURE → P32 (OLD CELLS)". 31번 계대했으면 P31, 한 번 더 하면 P32.
- 계대 번호는 세포가 얼마나 늙었는지를 알려 주므로 중요하다. 낮은 번호의 세포를 쓰는 것이 좋다.
- 8회차 수업: 바닥이 꽉 차면 자리·영양소 싸움으로 상태가 나빠져 플라스크 2~4개로 나눠 준다.

**사진으로 확인한 것**
- 사진 확인: 기존 플라스크 윗면 라벨 "NIH 3T3 P30 01/12/26 58" ❓(P30으로 읽힘. 판서·수업은 31. 날짜는 일/월/년이면 12월 1일). 결과를 바꾸지 않으므로 보고서에서는 판서 기준(P31 → P32 설명)으로 쓰고 라벨 번호는 단정하지 않는다.

| 기존 플라스크 라벨 |
|---|
| ![](images/05_flask_label-p30.jpg) |

**원리 심화 `[보충]`**
- 부착 세포는 성장을 돕는 바닥에 붙어 있어야 증식한다(anchorage dependence). 계대는 로그 증식기(log phase), 생존율 90 % 이상일 때 하라고 한다 [T2].
- ATCC는 NIH/3T3를 "꽉 차게(confluent) 두지 말라", 80 % 이하일 때 일주일에 두 번 이상 계대하라고 적었다. 새 용기에는 cm²당 3~5 × 10³개를 심고 배지는 일주일에 두 번 갈아 준다 [N1].
- 계산: T75에 3~5 × 10³ cells/cm² → 75 × 3000 = 2.25 × 10⁵개 ~ 75 × 5000 = 3.75 × 10⁵개.
- passage가 높은 세포는 형태, 자극 반응, 증식 속도, 단백질 발현, 형질전환 효율이 달라진다 [N3] (8회차).
- 해석: NIH/3T3는 원래 접촉 억제가 강했지만 점차 잃었다고 ATCC가 밝힌다(8회차 [N1]). 꽉 차기 전에 나누는 것은 자리 문제만이 아니라 세포 성질을 지키는 일이다.

### 4-2. PBS 세척과 트립신 처리

**수업 설명 `[수업]`**
- 배지를 버리고 PBS로 씻은 뒤 트립신을 넣는다.
- 트립신은 효소이고 세포를 바닥 표면에서 떼어 낸다. 떨어진 세포는 액체(배지) 속에 뜬다.
- 효소가 일하려면 37 °C에서 2~3분이 필요하다. 인큐베이터 안이 이 온도로 유지되므로 플라스크를 넣어 둔다. 판서: "2–3 MIN AT 37 °C".
- 한국인 대학원생: "PBS로 워싱을 하고 저걸로(트립신) 떼어 내는 거야."

**사진으로 확인한 것**
- 사진 확인 (영상): 마이크로피펫으로 플라스크에 액체를 넣는 장면, 판서 "FLASK WITH CELLS → TRYPSIN → CELL PELLET".
- 트립신을 넣은 뒤 배지를 더해 트립신을 멈췄는지는 녹음·영상에서 확인되지 않는다 ❓ (결과 표현만 "세포 현탁액을 모아"로 씀).

| 플라스크에 시약 넣기 |
|---|
| ![](images/03_trypsin_add.jpg) |

**원리 심화 `[보충]`**
- 트립신은 세린 단백분해효소(serine protease)로 세포를 떼는 데 흔히 쓴다. 세포–세포, 세포–기질 결합은 칼슘이 있을 때 부착 분자가 만든다. EDTA는 2가 양이온(Ca²⁺, Mg²⁺)을 붙잡아(킬레이트) 이 결합을 약하게 하므로 트립신과 함께 넣는다 [T1].
- 트립신은 37 °C에서 가장 활발하고 최적 pH는 7~9다. 고농도 트립신에 오래 두면 세포 표면 단백질이 벗겨지고 세포가 죽을 수 있어, 10분 이상 노출을 피하라고 한다 [T1].
- 세척은 칼슘·마그네슘이 없는 염 용액으로 하며, 해리 시약을 방해하는 혈청·칼슘·마그네슘의 흔적을 없애기 위해서다 [T2]. ATCC는 혈청에 트립신 억제제가 들어 있어 씻어 낸다고 적었다 [N1].
- 세포가 떨어지면 데운 완전배지를 트립신 부피의 두 배 넣어 트립신을 비활성화한다 [T1].
- ATCC의 NIH/3T3 절차는 트립신 처리 시간을 현미경으로 보며 5~15분, 세포를 흔들지 말 것, 잘 안 떨어지면 37 °C에 두라고 한다 [N1]. 수업의 2~3분, 37 °C는 이보다 짧은 쪽이다.
- 해석: PBS 세척(억제제·Ca²⁺ 제거) → 트립신·EDTA(부착 단백질 절단·Ca²⁺ 제거) → 혈청 든 배지(트립신 정지)는 모두 "부착을 끊었다가, 끊는 작용을 제때 멈추는" 한 흐름이다. 혈청은 세척 단계에서는 방해물이고 정지 단계에서는 브레이크다.

### 4-3. 원심분리와 세포 펠렛

**수업 설명 `[수업]`**
- 원심분리기로 돌리면 세포가 아래로 내려온다. 위의 배지는 버리고, 바닥에 모인 세포 덩어리(cell pellet)를 시딩에 쓴다.
- 1300 rpm으로 돌린다. 넣을 때는 반대쪽에 균형(balance)을 맞춰야 한다.

**사진으로 확인한 것**
- 사진 확인 (영상): 뚜껑을 연 원심분리기 안의 로터(튜브 꽂는 구멍들).
- 사진 확인 (12-09 추가 영상): 원심분리기 Labogene 416, 표시창 **1300 RPM(RPM 표시등 켜짐), 3 MIN**. 몇몇 프레임의 "300" "1 00"은 7세그먼트 깜빡임이 찍힌 것.
- 사진 확인 (영상): 원심분리 뒤 15 mL 원뿔 튜브를 들어 바닥을 보여 주는 장면. 바닥 끝에 세포가 모여 있다.
- 원심분리 시간: 3분 (12-09 추가 영상으로 확정).

| (a) 원심분리기 로터 | (b) 원심분리기 설정 1300 RPM, 3 MIN | (c) 원심분리 뒤 튜브 |
|---|---|---|
| ![](images/04_centrifuge_rotor.jpg) | ![](images/04_centrifuge_display.jpg) | ![](images/04_pellet_tube.jpg) |

**원리 심화 `[보충]`**
- 원심분리기 설정은 rpm이지만 시료가 받는 힘은 상대 원심력(RCF, × g)이다. g = 1.118 × 10⁻⁵ × r × rpm² (r: 회전 반경, cm) [C1].
- 계산: 1300 rpm에서 r = 10 cm → 189 × g, r = 15 cm → 283 × g, r = 20 cm → 378 × g (코드 계산). 로터 반경은 모른다.
- 권장 범위: 100~300 × g, 5~10분 [T1] / 200 × g, 5~10분 [T2]. 동결용은 100~400 × g, 5~10분 [R1].
- 해석: 반경 10~15 cm인 탁상형이라면 1300 rpm은 권장 범위 안으로 보인다. 시간 3분은 권장 5~10분보다 짧지만 펠렛은 모였다. 덜 가라앉은 세포가 상층액과 함께 버려졌을 수 있다(세포 수 미측정). 같은 rpm이라도 반경에 따라 힘이 다르므로 다른 원심분리기로 옮길 때는 × g로 맞춰야 한다.
- 균형: 튜브는 부피가 아니라 질량으로 맞추고, 마주 보는 튜브만 질량이 같으면 된다. 홀수면 물을 넣은 튜브로 맞춘다. 균형이 안 맞으면 심한 진동으로 장비가 망가지고 최악에는 로터가 부서져 사람이 다칠 수 있다 [C2].

### 4-4. 시딩(seeding)과 유지

**수업 설명 `[수업]`**
- 펠렛에 배지를 넣고 섞어 세포 현탁액(cell suspension, 배지 + 세포)을 만든다. 이것을 새 플라스크에 넣는 것을 시딩이라고 한다.
- 새 플라스크에 넣은 뒤 플라스크를 유지(maintain)하고 일정 기간마다 배지를 갈아 준다(전사본 "after every…" 이후 불명 ❓).
- 세포가 고르게 퍼지도록 섞고 펼친다(전사본 "evenly distributed" 추정).
- 인큐베이터에 넣은 뒤에는 배지를 갈아 세포주를 유지한다.

**사진으로 확인한 것**
- 사진 확인 (영상): 분홍색 배지가 든 새 플라스크를 기울여 들고 있다. 마커로 플라스크에 라벨을 쓰는 장면도 있다.

| 새 플라스크 (시딩) |
|---|
| ![](images/05_seeding_flask.jpg) |

**원리 심화 `[보충]`**
- T75는 배양 면적 75 cm², 권장 배지량 15~22.5 mL, TC 처리 [K1]. Sigma 프로토콜은 75 cm²에 10~30 mL를 제시한다 [T1].
- 펠렛을 데운 배지에 다시 풀고 살아 있는 세포를 세어(트리판 블루) 원하는 밀도로 묽혀 심는다 [T1]. 이번 시연에서 세포를 셌는지는 확인되지 않는다 ❓.
- 해석: 원심분리로 트립신이 섞인 액체를 버리고 새 배지에 푸는 것은 세포를 트립신에서 떼어 놓는 단계이기도 하다. ATCC 절차처럼 배지를 넣어 바로 나눠 심는 방법도 있으나(원심분리 없음) [N1], 이번에는 원심분리를 거쳤다.

### 4-5. 동결 보존 — 왜 얼려 두나

**수업 설명 `[수업]`**
- 세포 배양에서는 일상 배양 유지와 함께 나중을 위해 세포를 보존한다.
- 지금 키우는 배양이 없을 때 이 스톡에서 세포를 꺼내 배양을 이어 갈 수 있다(8회차 해동이 바로 그 과정).

**원리 심화 `[보충]`**
- 연속 세포주를 얼려 두면 유전적 변화(genetic drift), 노화, 미생물 오염, 장비 고장에 대비할 수 있다 [R1].
- 얼릴 세포는 로그 증식기에, 생존율 90 % 이상, 가능한 낮은 passage로 [R1].

### 4-6. 동결 배지와 DMSO

**수업 설명 `[수업]`**
- 동결 배지는 FBS + DMSO. DMSO는 세포에 아주 독할 수 있어 적은 양만 쓴다. 판서: FBS 90 % 900 µL + DMSO 10 % 100 µL = 1 mL.
- 세포와 동결 배지를 섞을 때는 아주 부드럽게 섞는다. 세포에 힘든 단계라 부드럽게 피펫팅한다.
- 한국인 대학원생: DMSO는 세포를 얼릴 때 쓴다. 얼릴 때 세포가 터지지 않게, 얼음 결정(전사본 "교회 돼" → 결정 ❓)이 생기지 않게.

**원리 심화 `[보충]`**
- 동결 보호제는 배지의 어는점을 낮추고 냉각을 늦춰 얼음 결정 위험을 줄인다 [R1]. 세포 안으로 들어갈 수 있을 때 가장 효과적이며 탈수를 돕고 세포 안 얼음을 늦춘다 [R2].
- DMSO·글리세롤은 보통 5~10 %(v/v)로 쓰고 세포가 견디는 가장 높은 농도를 쓴다. 글리세롤이 대개 DMSO보다 덜 독하다 [R2].
- 혈청이 든 배지의 표준 동결 배지는 완전배지 + DMSO 10 % [R1]. ATCC의 NIH/3T3 동결 배지는 완전배지 + DMSO 5 % [N1]. 이번 판서는 FBS 90 % + DMSO 10 %로 혈청 비율이 높은 조성이다.
- 세포와 동결 보호제가 만나는 평형 시간은 대부분 15분 이상, 45~60분 이하이며 너무 길면 독성이 생긴다 [R2].
- 해석: 수업의 "적은 양"은 5~10 % 범위를 가리키는 것으로 보인다. DMSO가 없으면 얼음이 세포를 망가뜨리고(8회차 2요인 가설), 너무 많거나 오래 두면 DMSO 자체가 세포를 해친다. 섞자마자 냉각 단계로 넘기는 것이 평형 시간 상한과 맞는다.

### 4-7. 천천히 얼리기와 단계적 보관

**수업 설명 `[수업]`**
- 바이알을 박스에 넣는다. 갑자기 얼면(sudden freezing) 세포에 좋지 않기 때문이다(전사본 "1டி good for cell" → 1 °C ❓, 냉각 속도로 추정). 판서 "PROTECT FROM SUDDEN …".
- 박스째 −80 °C에 24시간 둔 뒤 액체질소 탱크로 옮겨 영구 보관한다. 판서: "CELL + MEDIA → −80 °C 24 h → LIQUID N₂ −185 °C".

**사진으로 확인한 것**
- 판서 사진 확인.
- 사진 확인 (12-09 추가 영상): 바이알을 넣는 박스는 파란 뚜껑 + 투명 몸통 + 안쪽 바이알 칸 → Mr. Frosty 형태(상표는 안 보임). 냉동고 표시창 −80 °C (Thermo TSX). 액체질소 탱크 장면은 없다.

| (a) 냉각 용기 | (b) −80 °C 냉동고 |
|---|---|
| ![](images/07_cooling_box.jpg) | ![](images/07_freezer_-80.jpg) |

| 판서: 동결 경로 |
|---|
| ![](images/06_board_cryo.jpg) |

**원리 심화 `[보충]`**
- 천천히 식히면 세포 밖이 먼저 얼고 물이 빠져나가며, 너무 빨리 식히면 세포 안 얼음이 생긴다. Mazur 등은 얼음 결정과 용액 효과가 함께 손상을 준다고 보았다. 데울 때 재결정화도 대개 치명적이다 [R2].
- 몇 가지 예외를 빼면 1 °C/분 냉각이 바람직하다 [R2]. Mr. Frosty 같은 용기는 −1 °C/분에 매우 가까운 냉각 속도를 내도록 설계되었고 이소프로필 알코올과 기계식 냉동고만 있으면 된다 [R3]. 이소프로판올 용기를 쓰면 −80 °C에 하룻밤 둔다 [R1].
- 장기 보관은 −130 °C 아래여야 안정성이 보장된다. −80 °C에서 1년을 못 버틴 세포도 있다. 기상 보관(−130 °C)이면 대부분 충분하고 액상 보관의 위험을 피한다 [R2]. Thermo는 액체질소 위 기상, −135 °C 아래에 보관하라고 한다 [R1]. ATCC는 −70 °C 보관은 생존력을 잃게 한다고 적었다 [N1].
- 액체질소는 −196 °C(8회차 [D2]). 판서의 −185 °C는 이보다 높은 값이다.
- 계산: 실온 근처(약 +4~20 °C)에서 −80 °C까지 1 °C/분이면 약 84~100분. 24시간은 그보다 훨씬 길어 −80 °C 도달 뒤 머무는 시간이다.
- 해석: 판서의 −185 °C는 액체질소 자체의 끓는점(−196 °C)과 다르며, 탱크 기상 구간처럼 액체 위 공간의 온도를 가리킨 것으로 보인다(탱크 설정값은 모름). −80 °C는 1 °C/분 냉각을 끝내는 "경유지"이고, 대사가 사실상 멈추는 −130 °C 아래로 옮겨야 장기 보관이 된다.

## 5. 결과

| 단계 | 한 일 | 관찰·값 | 근거 |
|---|---|---|---|
| 준비 | 70 % 알코올 소독, 완전배지·동결 배지 준비 | 완전배지 10 mL = FBS 1 mL + P/S 100 µL + DMEM 8.9 mL / 동결 배지 1 mL = FBS 900 µL + DMSO 100 µL | 녹음, 판서 |
| 세척·트립신 | 배지 제거, PBS 세척, 트립신, 37 °C 2~3분 | 세포가 액체 속으로 떨어짐 | 녹음, 판서 |
| 원심분리 | 1300 rpm, 3분, 반대편 균형 | 튜브 바닥에 펠렛 | 녹음, 영상 |
| 시딩 | 펠렛 + 완전배지 → 현탁액 → 새 T75 | 분홍색 배지 플라스크 | 녹음, 영상 |
| 계대 번호 | P31 → 계대 → P32 (판서 설명) | 기존 라벨은 P30으로 읽힘 ❓ | 판서, 영상 |
| 동결 | 펠렛 + 동결 배지, 부드럽게 섞음 → 박스 → −80 °C 24 h → 액체질소 | 판서 −185 °C | 녹음, 판서 |

## 6. 고찰 (메모)

- 계대배양과 동결 보존은 앞단(세척 → 트립신 → 원심분리 → 펠렛)이 같고, 펠렛에 무엇을 넣느냐(완전배지 vs 동결 배지)에서 갈라진다. 판서도 그렇게 그려져 있다.
- 세 단계 모두 "충분하되 과하지 않게"가 원리다: 트립신(떼어 낼 만큼만, 10분 미만), 원심력(펠렛이 생길 만큼만, 100~300 × g), DMSO(얼음을 막을 만큼만, 5~10 %, 평형 60분 이하), 냉각(세포 안 얼음도 탈수 손상도 피하는 1 °C/분).
- 수업 값과 출처가 다른 곳: −185 °C vs 액체질소 −196 °C / DMSO 10 % vs ATCC NIH/3T3 5 % / 1300 rpm(장비 의존) vs × g 권장 / 트립신 2~3분 vs ATCC 5~15분. 모두 권장 범위 안이거나 장비·조건 차이로 설명된다.
- 8회차 해동과 짝: 얼릴 때는 천천히(1 °C/분), 녹일 때는 빨리(재결정화 방지). DMSO는 두 번 모두 노출 시간을 줄인다.
- 한계 메모(결론 근거 수준): 시연이라 세포 수·생존율을 재지 않았다. 원심분리 반경·시간을 몰라 × g를 범위로만 판단했다. 이번에 얼린 세포가 잘 살아나는지는 해동해 봐야 안다(마지막 회차라 이후 확인 없음).

## 7. 확인 필요 목록

| # | 내용 | 결과를 바꾸나 | 상태 |
|---|---|---|---|
| 1 | 마감일 | 예 | 2026-12-10 (주인 확인 12-08) |
| 2 | 공지·조사 과제 | 예 | 없음 (주인 확인 12-08) |
| 3 | 배지 교체 주기 | 아니오 | 녹음에서 끊김. ATCC 기준(일주일에 두 번)만 씀 |
| 4 | 원심분리 시간, 로터 반경 | 아니오 | 시간 3분 확정(12-09 영상). 반경은 모름, × g는 범위만 |
| 5 | 냉각 박스 종류(1 °C/분 용기인지) | 아니오 | Mr. Frosty 형태 확인(12-09 영상), 상표는 안 보임 |
| 6 | 다른 플라스크 규격(T25·T175) | 아니오 | 녹음 추정, 보고서는 T75만 |
| 7 | 기존 플라스크 라벨 P30 vs 판서 31 | 아니오 | 판서 기준 서술 |
| 8 | 트립신 뒤 배지로 중화했는지, 세포 계수 여부 | 아니오 | 확인 안 됨, 단정 안 함 |

📷 추가 캡처: 없음 (사진 별도 없음, 주인 확인 12-08).

## 전사 오인식 정정

maன்/ma → maintenance / presation → (cryo)preservation / ell culture → cell culture / pencil → penicillin / feum·fps → FBS(fetal bovine serum) / crerச protectant → cryoprotectant / fl·class → flask / trips → trypsin / en → enzyme / p·pet → pellet / cuse·cfuse·c fusing → centrifuge / seing → seeding / 3Q3 → NIH 3T3 / t2·t15 → T25·T175 ❓ / பசாஜ நம்பர் → passage number / quid nen·nr tank → liquid nitrogen tank / 원신 분리기 → 원심분리기 / 서버 → 서브컬처(subculture) / 팰렛 → 펠렛 / 드립실·트리스 → 트립신 / 교회 돼 → 결정 ❓ / fold or suddening → (cold shock or) sudden freezing ❓

## 참고 자료

원문을 열어 해당 문장을 확인한 것만 적었다 (12-08 확인). 8회차에서 확인한 [N1][N3][D2]는 다시 썼다([N1]은 계대·동결 항목을 12-08에 다시 확인).

- [N1] ATCC, *NIH/3T3 CRL-1658* — https://www.atcc.org/products/crl-1658
- [N3] ATCC, *Passage Number Effects in Cell Lines* — https://www.atcc.org/resources/technical-documents/passage-number-effects-in-cell-lines
- [T1] Sigma-Aldrich (MilliporeSigma), *Trypsin Cell Dissociation Protocol* — https://www.sigmaaldrich.com/US/en/technical-documents/protocol/cell-culture-and-cell-culture-analysis/mammalian-cell-culture/cell-dissociation-with-trypsin
- [T2] Thermo Fisher, *Subculturing Adherent Cells* (Gibco Cell Culture Basics) — https://www.thermofisher.com/us/en/home/references/gibco-cell-culture-basics/cell-culture-protocols/subculturing-adherent-cells.html
- [C1] Thermo Fisher, *Best practices for laboratory centrifuges* — https://www.thermofisher.com/us/en/home/life-science/lab-equipment/lab-equipment-learning-center/centrifuges/centrifuge-best-practices
- [C2] Eppendorf Lab Academy, *Centrifuge Safety* — https://www.eppendorf.com/fr-en/lab-academy/life-science/cell-biology/centrifuge-safety/
- [K1] Corning, *75 cm² U-Shaped Canted Neck Cell Culture Flask (430725U)* — https://ecatalog.corning.com/life-sciences/b2b/KR/en/Surfaces/Advanced-Cell-Culture-Surfaces/Corning%C2%AE-Cell-Culture-Flasks/p/430725U
- [R1] Thermo Fisher, *Freezing Cells* (Gibco Cell Culture Basics) — https://www.thermofisher.com/us/en/home/references/gibco-cell-culture-basics/cell-culture-protocols/freezing-cells.html
- [R2] F. P. Simione (ATCC) / Thermo Fisher, *Nalgene and Nunc Cryopreservation Guide* — https://documents.thermofisher.com/TFS-Assets/LSG/manuals/D21111.pdf
- [R3] Thermo Fisher, *Mr. Frosty Freezing Container (5100-0001)* — https://www.thermofisher.com/order/catalog/product/5100-0001
- [D2] X. Wang, E. Wang, G. Zhao, 「Advanced cryopreservation engineering strategies: the critical step to utilize stem cell products」, Cell Regeneration 12, 28, 2023 — https://doi.org/10.1186/s13619-023-00173-8
