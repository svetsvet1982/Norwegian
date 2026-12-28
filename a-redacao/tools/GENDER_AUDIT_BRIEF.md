# 전 인물 성별 일치 감사 (3차)

앞선 두 번의 점검에서 오류가 남았거나 남았을 수 있다. 이번에는 **주인공뿐 아니라 모든 인물**을 대상으로, 배정 시즌의 `src/*.src`를 한 줄씩 읽는다(제목, @헤더, 장면 제목, 지문, 대사 양쪽, @expressions 모두).

## 성별표
남: Heitor(주인공, 원래 여성 Helena에서 변경), Geraldo, Marco Antônio, Tomás, Yago, Benedito, Plínio, Renato, Cássio, Fausto, Carrara, Júlio, Anselmo, Lourenço, seu Arlindo, seu Jorge, Otávio
여: Regina, Sônia, Cleusa, Sílvia, Odete, Marta, Verônica(판사), Bia, dona Lúcia, Jussara, Priscila, Iara, Márcia
이 밖의 단역은 그 화에서 먼저 정해진 성별(화자 라벨의 -o/-a, 관사, dona/seu)을 따르고, 같은 인물이 화·장면 사이에 흔들리면 고친다.

## 줄마다 확인할 것
각 대사에서 (1) 화자 (2) 듣는 사람 (3) 언급 대상의 성별을 정하고 다음이 맞는지 본다.
- 화자 자신: obrigado/a, 보어 형용사·과거분사, eu mesmo/a, sozinho/a
- 듣는 사람: o senhor/a senhora, seu/dona, 형용사, bem-vindo/a, meu filho/minha filha, menino/a, moço/a
- 3인칭: ele/ela, dele/dela, o/a, lo/la, 관사 + 직업명(o/a repórter, o/a juiz/juíza, o/a prefeito/a, o/a porta-voz), 분사
- 복수: 남녀 혼성은 남성 복수, 여성만이면 여성 복수(nós duas / os dois)
- 화자 라벨(Atendente, Balconista 등)이 있는 단역의 성별 일관성
- 한국어: 화자 성별에 맞는 호칭(남자가 부를 땐 형/누나, 여자가 부를 땐 오빠/언니), 아저씨/아줌마, 총각/아가씨, 아들/딸, 그/그녀, 원문과 성별이 같은지, 바꾸면서 깨진 조사
- Heitor가 원래 여성이어서 생긴 여성 전제 내용(대화 상대의 반응, 연애·가족 화제, 복장, 신체 경험 포함)
- 다른 여성 인물이 1·2차 수정에서 남성형으로 잘못 바뀐 곳

문법적으로 성이 고정된 명사(a testemunha, a pessoa, a vítima, a fonte, o personagem 등)를 받는 일치는 맞는 것이므로 두되, 남성 인물을 가리키는 대명사가 어색하게 읽히면 보고한다. 문제없는 문장은 바꾸지 않는다.

고쳤으면 `python3 tools/build_md.py src/x.src sNN/<기존 파일명>.md`로 재빌드, `python3 tools/check_eps.py src/sNN*.src` 0건 확인. git 명령은 일절 금지. 배정 밖 파일 수정 금지.
보고: 고친 곳 전부를 "파일:줄 — 전 → 후"로. 애매해서 둔 것은 따로. 없으면 없다고.
