# 주인공 성별 변경 지침 — Helena(여) → Heitor Duarte(남, 29, 에이토르)

이름은 이미 일괄 치환했다(Helena→Heitor, 엘레나→에이토르, Heloísa→Hélio, 엘리우). 남은 일은 배정 시즌 `src/sNNeMM.src` 12화를 **처음부터 끝까지 전부 읽고** 주인공이 남성이 되도록 고치는 것이다. 검색만으로 끝내지 않는다(성별은 이름 없는 문장에도 숨어 있다).

## 고칠 것
- **포르투갈어 성 일치**: 주인공이 말하거나 주인공을 가리키는 형용사·분사·명사·대명사·관사. obrigada→obrigado, nervosa→nervoso, sozinha, cansada, a repórter nova→o repórter novo, a jornalista→o jornalista, ela/dela→ele/dele, a Heitor→o Heitor, da/na/pela Heitor→do/no/pelo Heitor, para ela→para ele, mesma, própria, contratada, "a senhora"→"o senhor", dona Heitor→seu Heitor, moça→moço/rapaz, menina→menino, filha→filho, minha filha→meu filho, amiga, colega(관사), "a testemunha/a informante"처럼 문법상 고정 성인 명사는 유지하되 지시어를 맞춤. 지문(`>`)과 @summary, @expressions 뜻도 포함.
- **한국어**: 그녀→그, 딸→아들, 아가씨→총각/청년, 언니→형 등 주인공의 성별에 따라 달라지는 호칭과 말. 여자만 쓰는 호칭을 주인공이 쓰는 경우도 고친다(언니→누나, 오빠→형).
- **내용**: 여성 전제인 대사·일상 묘사(미용실 여성 시술, 가방·복장 표현 등)는 남성에게 자연스럽게. 사건·분량·구성은 바꾸지 않는다.
- Geraldo, Regina, Cleusa, Sônia, Bia(여성 룸메이트 그대로) 등 **다른 인물의 성별은 바꾸지 않는다.** 주인공이 아닌 여성을 가리키는 ela/obrigada를 잘못 바꾸지 않는다.

## 마무리
턴을 늘리거나 줄이지 않는 것이 원칙. 자기 시즌을 `tools/build_md.py`로 재빌드(기존 md 파일명 유지)하고 `python3 tools/check_eps.py src/sNN*.src` 0건 확인, 핵심 표현이 대사와 여전히 일치하는지 확인. git 명령 금지, 자기 시즌 밖 파일 수정 금지.
보고: 화별 수정 줄 수와 판단이 필요했던 것만 짧게.
