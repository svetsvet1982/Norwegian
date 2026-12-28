# 에피소드 집필 지침 — 《A Redação》 (pt-BR)

`a-redacao/PLAN.md`(기획서, **전체를 먼저 읽을 것**)가 최우선 기준. 이 문서는 형식과 시즌 간 연결 설정을 정한다.

## 작업
배정 시즌 12화를 **순서대로 한 화씩** 쓴다. 72화 표의 줄거리·말하기 기술·일상 장면을 반드시 구현한다.
- 원본: `a-redacao/src/sNNeMM.src`
- 빌드(`a-redacao/`에서): `python3 tools/build_md.py src/sNNeMM.src sNN/epMM_<Slug>.md` (Slug = 포르투갈어 제목의 ASCII 표기를 `_`로 연결, 문장부호 제거. `mkdir -p sNN` 먼저)
- 검증: `python3 tools/check_eps.py src/sNN*.src` → 문제 0건까지 고친다.
- git 명령 금지. 배정 시즌 밖 파일 수정 금지. 임시 파일이 필요하면 자기 전용 하위 폴더에만.
- 화마다 실제 대사를 직접 쓴다. 스크립트로 문장을 조합·반복 생성하거나 상투적 대사로 턴 수를 채우지 않는다.

## 원본 형식 (빌더가 파싱)
```
@title: O primeiro dia (첫 출근)
@season: S1 · No Ar
@ep: 1
@place: ...(한국어)
@skill: ...(표의 말하기 기술)
@daily: ...(표의 일상 장면)
@level: B1 중심 + B2
@summary: 한국어 2~3문장

## 1. 장면 제목 — 장소, 시간
Heitor: Bom dia! ... || 안녕하세요! ...
> (Heitor, pensativa) Frase. || (생각에 잠긴 에이토르) 번역.

@expressions
Deixa eu só completar | B1 | [끼어들기] 제가 마저 말할게요 | 장면 3
```
- `@season`: S1 · No Ar / S2 · As Fontes / S3 · O Debate / S4 · A Corrente / S5 · Os Anunciantes / S6 · O Processo
- 대사 한 줄 = 한 턴, ` || ` 정확히 한 번. 장면 제목의 번호는 `## 1.`부터.
- 핵심 표현 12개 이상: 대사에 실제로 나온 것만, 레벨 A2/B1/B2/C1, `[상황태그]`, `장면 n` 정확히. 지역어(uai, trem, sô)는 표현 목록에 넣지 않는다.

## 규격
- 대사 **135~145턴 목표**(허용 130~150), 장면 8~12개, 한 턴 약 35단어 이하, 일상 장면 2개 이상(표의 것 포함).
- 말하기 기술 1개를 인물이 대사로 짚어 설명하고 시연한다.
- 독백 금지: 같은 화자 연속 금지(지문을 사이에 끼워도), 모든 장면 2인 이상. 방송 멘트도 게스트·청취자·조정실과 주고받기.
- 난이도: S1 B1→B2 · S2 B2 · S3 B2 · S4 B2→C1 · S5 C1 · S6 C1. 어휘·문장 길이로 조절.

## 포르투갈어 (pt-BR)
- 브라질 표준만. 유럽식 어휘·철자(autocarro, telemóvel, facto, equipa, registo), tu+2인칭 동사형, ênclise 중심 어순 금지. 구어는 próclise, tá/né/pra/a gente 자연스럽게, 방송 중에는 더 정제.
- 2009 정서법, 악센트·틸드·cedilha 정확. 접속법(se eu puder, quando ele chegar), 연음(no, pelo, nesse, dele), 전치사(ir a/para, assistir a, gostar de) 정확.
- 금액·수치: R$ 1,2 milhão. 시각은 "às oito e meia".
- mineiro(uai, trem, sô)는 Cleusa·소도시 상인만 화당 1~3회, 번역 옆에 뜻 병기. Tomás만 "tu vai/tu sabe"를 가끔(10% 이하). 비속어 금지.
- 한국어 번역은 줄 단위로 자연스럽게. 말투는 PLAN §3-2 표를 따른다.

## 시즌 간 고정 설정 (병렬 집필이므로 반드시 준수)
**호칭**: S1에서 Heitor는 Geraldo에게 "o senhor"(중반부터 você 혼용 가능), S1E12 말미에 "seu Geraldo"+você로 전환하는 장면. S2부터 "seu Geraldo"+você. Geraldo→Heitor는 "Heitor/você". 동료끼리 você.
**시장**: Santa Rita do Vale의 현직 시장은 **prefeita Odete Meireles**(여성). S1E9 제목은 `A prefeita no ar`. 도전 후보 Cássio Delgado, Fausto Bragança(S3부터). S1의 행인은 익명.
**추가 고정 인물**: Bia(에이토르의 셰어하우스 룸메이트) · seu Arlindo(집주인) · dona Lúcia / seu Jorge(에이토르의 부모, 고향은 허구 소도시 Pouso das Acácias, 전 직장 지방지 Tribuna das Acácias) · Jussara(S1 제보 간호사) · Dr. Otávio Nunes(S1 병원 행정 책임자) · Priscila Amorim(Hidrovale 홍보 담당) · Dra. Iara Bastos(S5 제3자 조정자) · Márcia(Vale Verde 주민단체 대표, 광산 반대) .
이 밖의 새 고유명사는 최소화하고 그 화/시즌 안에서만 쓴다.
**시즌 결말**
- S1: 산부인과(maternidade) 폐쇄는 **유예**(완승 아님). E12 끝에 Hidrovale 수질 관련 익명 제보 → S2.
- S2: Renato(Hidrovale 엔지니어)는 수질 검사 결과 조작·요금 문제를 제보. E12에서 철회하려다 익명 유지 조건으로 남고, 입증된 부분만 방송. Anselmo Ferraz 측이 법적 대응을 예고(경고 서한은 E11, 작성자 Dr. Lourenço Matos) → S6. Banco Pedra Lavrada 흔적은 미확인으로 남김.
- S3: E12 개표 결과 Odete 재선(근소), Fausto는 2위이며 영향력 유지. 득표 수치는 허구.
- S4: 가짜 음성은 합성으로 판명. 누가 만들었는지는 단정하지 않음. E12에서 "Carta da Redação"(뉴스룸 헌장) 채택 → S5.
- S5: E8 하루 파업. E12 합의: Grupo Meridiano는 소수 지분만 인수, Benedito 대표 유지, 편집권 조항(Carta 기반) 계약 명문화, Sônia 자리와 Júlio 특파원직은 조건부 유지, Geraldo는 남고 Regina가 부편집장. 불완전한 타협.
- S6: E10 판결: Anselmo의 손해배상 청구는 대부분 기각, 부정확했던 표현 하나는 정정 방송 명령. 상대 항소 가능성 남음. E9에 Tribuna das Acácias가 편집장직 제안, E12에서 Heitor는 Candeeiro에 남아 처음 메인 진행, 마지막 장면은 S1E1의 교통카드 충전과 호응.

## 안전·허구
PLAN §2-2, §6, §8의 규칙 엄수: 모든 인물 성인, 성적 묘사·폭력 묘사 없음, 전부 허구, 실존 인물·정당·기업·브랜드·앱 이름 금지, 법 조문 금지, 선동 발언은 간접화법, 양측 균형, «o presidente», «a oposição», «um parceiro comercial» 표기.

## 보고
끝나면 화별 `turns/scenes/expr` 한 줄씩, check_eps 결과, 시즌 안에서 새로 만든 고유명사 목록만 간단히 보고.
