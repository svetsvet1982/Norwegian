# 재점검 지침 — 남성 주인공 Heitor(에이토르, 29) 2차 확인

주인공은 원래 여성(Helena)이었고 한 차례 남성으로 고쳤다. 배정 시즌 `src/*.src`를 **전부 읽으며** 남은 흔적을 찾아 고친다.

1. 포르투갈어: 동사 활용·시제 자체는 성별과 무관하므로 바꾸지 않는다. 확인 대상은 ser/estar/ficar/sentir-se 등 뒤의 보어 형용사, 수동태·복합 구문의 과거분사(foi chamada→chamado), obrigado, mesmo/próprio/sozinho/só, 대명사(ela/dela/a/la), 관사·명사(a repórter, a nova, uma), 남녀 혼성 복수(nós duas→nós dois), 지문·@summary·@expressions. 다른 사람이 Heitor에게 하거나 Heitor를 두고 하는 말 포함.
2. 한국어 어투: Heitor의 대사가 29세 남성의 말로 자연스러운지(어머, 어쩜, ~하지 뭐야, ~라니까~ 식의 여성스러운 감탄·어미, 언니/오빠 호칭, "저희 엄마랑 짜신" 류는 맥락대로). 존댓말 단계와 반말 관계는 바꾸지 않는다(PLAN §3-2). 억지로 거친 말투로 만들지 않는다. 상대가 Heitor를 부르는 호칭(아가씨, 언니, 딸, 양, 누나, 그녀)도 확인.
3. 여성 전제 내용(복장, 화장, 핸드백, 머리, 임신·생리 등 개인 경험 언급) 확인.
4. 다른 여성 인물(Bia, Regina, Cleusa, Sônia 등)의 여성형이 1차 수정에서 **잘못 남성형으로 바뀐 곳**도 찾는다.

문제없는 문장은 그대로 둔다. 고쳤으면 `python3 tools/build_md.py src/x.src sNN/<기존 파일명>.md`로 재빌드하고 `python3 tools/check_eps.py src/sNN*.src` 0건 확인. git 명령 금지, 배정 밖 파일 수정 금지.
보고: 고친 곳 전부를 "파일:줄 — 전 → 후" 목록으로. 없으면 없다고.
