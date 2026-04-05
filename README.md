# RAMCAssist Agent

### 소개
RAMCAssist는 레드아미 마인크래프트 서버 운영의 편의를 위해 제작된 툴입니다.   
별도의 포트포워딩이 필요하지 않으며 어떤 환경에서도 사용할수 있습니다.

### 기능
- 마인크래프트 서버 자동저장
- 전용 GUI로 외부에서 명령어 입력, 로그 감시 등 서버 관리 가능 (RAMCAssist Hub와 연동해야 가능)

### 설치 및 설정
RAMCAssist를 사용하기 위해서는 **config.json**및 **rcon.json**에 기본 설정을 입력해야 합니다.   

#### **파일 위치**
마인크래프트 서버 버킷 폴더에 **ramcassist-agent**폴더를 넣으세요.

#### **config.json**

1. **mainserverhost**항목에 메인 서버 주소를 입력합니다.   
**주의**: x.x.x.x인 IPv4 주소도 문자열로 입력해야 합니다.
2. **mainserverport**항목에 메인 서버 포트를 정수형 값으로 입력합니다.
3. **save_delay**는 서버의 자동저장 주기입니다. 초 단위이며 기본은 600초(10분)입니다.
4. **save_comment**는 서버가 저장될때 마인크래프트 서버에 실행할 명령어입니다. 마인크래프트 명령어 형식으로 실행됩니다.

#### **rcon.json**

1. **rcon_host**항목에 마인크래프트 서버 RCON에 접속할 주소를 입력합니다.   
로컬에서 프로그램을 실행할경우 **localhost** 또는 **해당 컴퓨터의 사설 IP 주소**를 입력하세요.
2. **rcon_port**항목에 마인크래프트 서버 RCON의 포트를 정수형 값으로 입력합니다. **주의**: 마인크래프트 서버 버킷 기본설정은 25575입니다. 포트를 변경한 경우 바꾸세요.
3. **rcon_password**은 마인크래프트 서버 RCON에 접속하기 위해 필요한 비밀번호입니다.   
서버 버킷의 **server.properties**파일의 **rcon.password**의 값을 입력하세요.

### 사용법
**ramcassist-agent**의 **src**폴더에서 **ramcassist-agent.py**를 실행하거나  
**ramcassist-agent** 디렉토리에서 <pre><code>python ramcassist-agent.py</pre></code>을 실행하세요.

### License

This project is licensed under the MIT License.

You are free to use, modify, and distribute this software with proper attribution.

See the LICENSE file for more details.