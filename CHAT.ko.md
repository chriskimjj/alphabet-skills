[알파벳 스킬](README.ko.md) / 채팅 설정 &nbsp; · &nbsp; [English](CHAT.md)

# ChatGPT와 Claude에서 쓰기

[**채팅용 TXT 받기 ↓**](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skills-Chat.txt) &nbsp; · &nbsp; [스킬 등록용 ZIP 받기](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skill-Upload.zip)

두 파일 모두 여섯 명령을 영어와 한국어로 쓸 수 있습니다. 아래에서 한 가지 방법을 고르세요. 터미널은 필요 없습니다.

## 지금 대화에서 써보기

1. 채팅에 `Alphabet-Skills-Chat.txt`를 첨부하세요.
2. 아래 문장을 파일과 함께 보내세요.
3. 다음 메시지로 `뉴스레터 이름 지어줘 r`을 보내세요. 이름을 짓기 전에 내 부탁을 어떻게 이해했는지만 말하고 멈추면 됩니다.

```text
첨부한 알파벳 스킬을 이 대화에 적용해줘.
r 사용 예시 하나만 보여줘.
```

이 방법은 해당 대화에서만 적용됩니다. 새 대화에서도 계속 쓰려면 프로젝트에 한 번 넣어두세요.

## 프로젝트에 저장해 두기

**ChatGPT** · 기존 프로젝트를 열거나 새로 만드세요. TXT를 프로젝트 소스에 추가한 뒤 **⋯ → Project settings → Instructions**에 아래 지침을 붙여 넣고 저장하세요. [ChatGPT 프로젝트 공식 안내](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

**Claude** · 기존 프로젝트를 열거나 새로 만드세요. **Project knowledge**에 TXT를 추가한 뒤 **Set project instructions**에 아래 지침을 붙여 넣고 저장하세요. [Claude 프로젝트 공식 안내](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

```text
이 프로젝트에서는 Alphabet-Skills-Chat.txt를 한 글자 명령의 설명서로 써줘.
e, eee, n은 단독 메시지일 때만, d와 g는 단독 또는 요청 끝에서 적용해.
요청 끝에 한 칸 띄고 r을 붙이면 내 뜻을 쉬운 말로 되짚고 멈춰줘.
r일 때는 내가 언급한 파일이나 링크를 열지 말고 작업도 시작하지 마.
L에 목표 점수가 붙으면 평가 요청이야. 최대 시간을 안 썼으면 먼저 물어봐.
대문자와 한글 자판 별칭은 파일의 규칙을 따르고, 대화하던 언어로 답해줘.
```

**그 프로젝트 안에서 새 채팅**을 열어보세요. 앱에 설정 메뉴가 없다면 같은 계정으로 웹에서 설정할 수 있습니다.

## 스킬 하나로 등록하기

직접 만든 스킬을 올릴 수 있는 계정이라면 [`Alphabet-Skill-Upload.zip`](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skill-Upload.zip) 내용을 확인하고 **압축된 채로** 올리세요. 이 작은 ZIP에는 `alphabet/SKILL.md` 한 파일이 들어 있습니다. 큰 `Alphabet-Skills.zip`은 로컬 설치용입니다.

- **ChatGPT** · **Plugins → Skills → Add → Upload from your computer**에서 올리세요. 검사가 끝나면 사용 가능한 상태인지 확인하세요. [ChatGPT 스킬 공식 안내](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** · **Settings → Capabilities**에서 코드 실행과 파일 생성 설정을 확인하세요. **Plugins → Add → Upload plugin**에서 올리고 `alphabet`을 활성화하세요. 사이드바에 **Customize**가 보이면 **Customize → Skills → + → Create skill → Upload a skill**로 들어가세요. [Claude 스킬 공식 안내](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

계정과 조직에 따라 메뉴와 권한이 다릅니다. 업로드가 없으면 프로젝트 방식을 쓰세요. 처음에는 `alphabet`을 직접 선택해 확인하고, 다음에는 스킬 이름을 빼고도 반응하는지 확인하세요. 앱이 스킬을 자동으로 고르는 방식은 대화에 따라 달라집니다.

## 세 문장으로 확인하기

| 보내는 메시지 | 기대하는 답 |
| --- | --- |
| `환영 메일 써줘 r` | 요청의 뜻만 되짚습니다. 초안은 아직 쓰지 않습니다. |
| `e` | 방금 답한 내용을 더 쉽게 풉니다. |
| `메일 다듬어줘 L명확성 8.5` | 작업 전에 총 몇 분까지 쓸 수 있는지 묻습니다. |

첫 테스트에서 바로 메일을 쓰면 `r` 앞을 띄웠는지, 현재 대화에서 파일과 지침을 읽을 수 있는지 확인하세요. 프로젝트 안에 새 채팅을 열어 다시 테스트하세요. 도구 권한은 평소대로 유지하세요.

N은 확인 가능한 자료를 기준으로 답합니다. 파일 도구가 없으면 D와 G는 폴더 구성안과 결정을 채팅에 보여줍니다. L의 전체 평가에는 시계와 독립 평가자가 필요해요. 평가할 수 없으면 점수를 지어내지 않고 이유를 알려줍니다.

[여섯 키 눌러보기](https://chriskimjj.github.io/alphabet-skills/ko/) · [코딩 에이전트에 설치하기](INSTALL.ko.md)
