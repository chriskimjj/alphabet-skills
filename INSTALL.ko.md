[알파벳 스킬](README.ko.md) / 에이전트 설치 &nbsp; · &nbsp; [English](INSTALL.md)

# 프로젝트 하나에 설치하기

ChatGPT와 Claude 채팅 앱은 [채팅 설정](CHAT.ko.md)을 보세요. 파일을 다루는 에이전트라면 [설치 절차](AGENTS.md)를 읽고 설치해 달라고 하거나 아래 명령을 직접 실행하세요.

## 1. 파일 받기

[Alphabet-Skills.zip](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skills.zip)을 받아 **작업할 프로젝트 밖에** 압축을 푸세요. 저장소를 복제한 폴더를 써도 됩니다. 터미널에서 `install.py`가 있는 폴더로 이동하세요. 설치기는 Python 3.8 이상에서 표준 라이브러리만 쓰며 오프라인으로 동작합니다. Windows에서는 필요하면 `python3` 대신 `py -3`를 쓰세요.

## 2. 지금 쓰는 에이전트 선택하기

**Codex**라면 따옴표 안에 실제 프로젝트 폴더 경로를 넣고 두 줄을 차례대로 실행하세요.

```sh
python3 install.py codex --workspace "/path/to/project"
python3 install.py codex --workspace "/path/to/project" --check
```

다른 에이전트를 쓴다면 두 줄 모두 아래 표에 맞게 바꾸세요. 두 번째 줄 끝에는 `--check`를 붙이세요. 프로젝트에 파일을 쓰지 않고 설치 상태만 확인합니다.

| 에이전트 | `python3 install.py` 뒤에 넣을 내용 | 스킬 폴더와 지침 파일 |
| --- | --- | --- |
| Claude Code | `claude --workspace "/path/to/project"` | `.claude/skills/` + `CLAUDE.md` |
| Codex | `codex --workspace "/path/to/project"` | `.agents/skills/` + `AGENTS.md` |
| Hermes | `hermes --profile-dir "/path/to/profile" --workspace "/path/to/workspace"` | `<profile>/skills/` + `<workspace>/HERMES.md` |
| OpenClaw | `openclaw --workspace "/path/to/workspace"` | `skills/` + `AGENTS.md` |
| Aside | `aside --workspace "/path/to/project"` | `.alphabet-skills/` + `AGENTS.md` |

- **사용자 전체에 적용** · `codex`와 `claude`는 `--workspace`를 빼면 현재 사용자 범위에 설치합니다. 설정 위치는 각각 `CODEX_HOME`과 `CLAUDE_CONFIG_DIR`을 따릅니다. Codex 사용자 스킬은 `~/.agents/skills/`에 둡니다.
- **Hermes / OpenClaw** · 지금 활성화된 프로필과 작업 폴더를 지정하세요. Hermes에 같은 글자가 한 곳에만 있으면 그 분류를 유지합니다. 새 스킬은 `skills/alphabet/` 아래에 둡니다. 단축키를 쓸 작업 폴더마다 설치하세요.
- **그 밖의 에이전트** · 에이전트가 읽을 수 있는 스킬 폴더와 실제로 불러오는 지침 파일을 지정하세요. 전용 스킬 메뉴가 없어도 쓸 수 있는 방법입니다.

```sh
python3 install.py custom --skills-dir "/path/to/skills" --rules-file "/path/to/instructions.md"
```

## 3. 새 대화에서 확인하기

`--check` 결과에 `changed 0 files`가 나오면 설치 파일과 호출 규칙이 일치합니다. 이제 **해당 프로젝트에서 새 대화**를 열고 아래 메시지를 하나씩 보내세요.

| 메시지 | 기대하는 동작 |
| --- | --- |
| `프로젝트 이름 지어줘 r` | 이름을 짓지 않고 요청의 뜻만 되짚은 뒤 멈춥니다. |
| `제목 다듬어줘 L명확성 8.5` | 작업을 시작하기 전에 최대 시간을 묻습니다. |

첫 테스트가 실패하면 해당 작업 폴더에서 위 지침 파일을 불러오는지 확인하세요. 더 우선하는 지침이나 같은 글자로 된 다른 스킬이 있는지도 살펴본 뒤 새 대화에서 다시 시도하세요. 기존 권한 설정은 그대로 두세요. D와 G로 문서를 저장하려면 쓰기 권한이, L 전체 평가에는 시계와 독립 평가자가 필요합니다.

## 어떤 파일이 바뀌나요?

설치기는 스킬 폴더 여섯 개를 복사하고 `.alphabet-installed.json`에 파일별 해시를 기록합니다. 지침 파일에는 시작과 끝이 표시된 블록 하나를 관리합니다. 다른 지침은 유지합니다. 공동 프로젝트라면 [호출 규칙](ROUTING.md)과 [설치기](install.py)를 먼저 살펴보세요.

**업데이트** · 새 버전에서 같은 명령을 실행하세요. 직접 수정한 파일이나 다른 스킬과 충돌하면 그 파일을 보존합니다. 두 버전을 비교해 유지할 내용을 정하세요.

**제거** · 지침에서 해당 에이전트의 `alphabet-skills` 시작과 끝 표시를 포함한 블록만 지우세요. 설치 기록을 확인해 직접 수정한 파일과 다른 곳에서 쓰는 파일을 보존하세요. 다른 프로젝트에서도 쓰지 않을 때만 기록에 있는 스킬 파일과 기록 파일을 지우고 새 대화를 여세요.

## 직접 빌드하기

저장소 루트에서 `python3 -m unittest discover -s tests`로 검사한 뒤 `python3 package.py Alphabet-Skills.zip`을 실행하세요. ZIP에는 채팅용 TXT, 등록용 ZIP, `portable/SKILL.md`, 설치와 재빌드에 필요한 파일이 들어갑니다.

[Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://developers.openai.com/codex/skills) · [Hermes](https://hermesagent.com/docs/user-guide/features/skills) · [OpenClaw](https://docs.openclaw.ai/tools/skills) · [Aside](https://docs.aside.com/help/tasks)
