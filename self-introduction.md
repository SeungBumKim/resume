# 자기소개 문안

## 1. 업무 방식과 협업

17년간 상용 임베디드 제품에서 C/C++ 미들웨어와 SDK를 개발하고 여러 플랫폼에 적용해 왔습니다. TWS 오디오 SDK 개발에서는 알고리즘과 검증 담당자를 이끌고, 제품별 DSP 포팅은 단독으로 맡았습니다. QCC와 Airoha 기반 제품에 SDK가 적용돼 양산됐습니다.

차량용 헤드유닛에서는 오디오 SDK를 단독 개발하고 개발 PM을 겸해 고객 요구사항 분석과 기술 이슈 대응을 맡았습니다. Telechips 타깃에는 직접 통합했고, Qualcomm 기반 AAOS 타깃은 샘플 장비에서 사전 검증한 뒤 고객사 통합 이미지에서 동작을 확인했습니다. 이전에는 Android 월패드의 홈 IoT 전환을 분석부터 배포까지 단독으로 맡았고, 출시된 제품은 해외 주택 단지에 설치됐습니다.

## 2. 기술 전문성

제품마다 다른 오디오 경로와 DSP 자원 제약을 분석해 공통 C/C++ SDK의 공개 API와 플랫폼 통합 방식을 설계해 왔습니다. TWS 제품에서는 칩셋별 입출력 버퍼와 지연을 분석하고 고정소수점 변환과 SIMD 최적화로 연산 제약에 대응했습니다. Airoha 타깃에서 오디오가 끊겼을 때는 플랫폼 코드를 분석해 오디오 체인 동작에 따라 CPU 성능이 달라지는 점을 확인하고, SDK 실행에 필요한 처리 성능을 확보했습니다.

차량용 외장 앰프에서는 SigmaStudio 환경에서 ADI SHARC+ DSP에 오디오 SDK를 포팅하고, 실차에서 SDK 적용 전후의 음향 효과를 검증하기 위한 튜닝 도구와 태블릿 앱, 제어 서버를 개발했습니다. 실차 PoC 결과는 후속 헤드유닛 양산 개발로 이어졌습니다. 최근에는 SDK 개발, 알고리즘 개선, 포팅에 AI 도구를 활용합니다. 차량 오디오 튜닝 도구는 AI로 장비 연동과 UI를 구현한 뒤 실제 헤드유닛에서 청음으로 검증했고, 사내 음향 엔지니어가 차량 튜닝에 사용했습니다.

## 3. 리멤버 프로필 소개

17년 경력의 시니어 임베디드 소프트웨어 엔지니어입니다. 차량용 오디오 SDK를 단독 개발하며 개발 PM을 겸했고, TWS SDK 개발에서는 기술 리드로 개발을 이끌고 DSP별 포팅을 맡아 양산 적용까지 연결했습니다. C/C++ SDK 설계, AAOS 및 DSP 플랫폼 통합, 실장비 성능 검증과 제품 적용을 맡아 왔습니다.

## 4. 리멤버 채용 서비스용 소개 (기존 원문)

저는 상용 임베디드 제품과 플랫폼 소프트웨어를 개발하며, 제품 요구사항을 SDK 기능, Public API, 통합 기준으로 구체화하고 실제 제품 적용까지 연결해온 Senior Embedded / Platform Engineer입니다. 상용 Embedded APP/Middleware, Android, Linux 시스템, 멀티플랫폼 개발도구, IoT 제품 플랫폼, Cross-platform SDK를 경험하며 제품의 기능 구현뿐 아니라 플랫폼 간 연동과 검증, 릴리즈까지 책임 범위를 넓혀왔습니다.

최근에는 Android App/Framework/HAL, TWS DSP, AAOS IVI/Embedded Linux, AI Edge 등 서로 다른 OS, SoC 환경에서 오디오 SDK를 구현, 개발하고 있습니다. 타깃별 오디오 경로, 입출력 버퍼, 실행 자원 제약을 분석해 SDK 통합 방식을 설계하며, 플랫폼마다 달라지는 기능, 지연, 유지보수 범위를 비교해 적용 위치와 구현 방식을 결정합니다. 단순 포팅에 그치지 않고, 공통 SDK가 여러 제품 환경에서 유지될 수 있도록 기능 구현, API 설계, 통합, 검증을 연결하는 것이 강점입니다.

성능 분석에서는 지연, 메모리, 연산량, 버퍼, 호환성 이슈를 재현하고 원인을 분리한 뒤, 타깃 제약에 맞춰 구현을 조정합니다. 단위, 회귀 테스트와 CI/CD 기반 빌드, 패키징, 검증 절차를 함께 운영해 성능 개선이 다음 통합과 릴리즈에서도 확인될 수 있도록 했습니다. 프로젝트 성격에 따라 개발, 테크 리더 역할을 맡아 기술 판단과 인터페이스 기준을 문서화하고, 외부 협력사와 연동 이슈를 조율해 개발 과정의 불확실성을 줄였습니다.

차량용 외장 앰프에서는 ADI SHARC+ DSP와 Audio Weaver 환경에 SDK를 통합하면서 메모리, 연산량, 지연 제약을 검증해 PoC를 완료했습니다. 이후 Qualcomm SA 계열 양산 대상과 Telechips AAOS 헤드유닛에서도 각각 SDK 기능 개발, 포팅과 오디오 경로 통합을 수행했습니다. TWS DSP에서는 입출력 버퍼와 연산 방식을 최적화해 일부 Airoha, QCC 타깃의 제품 탑재와 양산까지 연결했습니다. 이러한 경험을 통해 플랫폼이 달라져도 요구사항을 SDK 구현과 검증 기준으로 구체화하는 역량을 쌓았습니다.

앞으로도 SDK와 플랫폼 소프트웨어의 설계, 통합, 성능, 품질 역량을 심화해, 여러 제품과 플랫폼에 적용 가능한 기술 기반을 만드는 Senior Engineer로 성장하겠습니다.

- 핵심 분야: Embedded / Platform Software, SDK Development, System Integration, Middleware, Public API Design, Productization
- 최근 경험: Cross-platform Audio SDK, Android App/Framework/HAL, TWS DSP, AAOS IVI, Embedded Linux, AI Edge
- 기술 역할: SDK 구현, 개발, API 설계, 모듈화, 플랫폼 통합, 성능 분석, 최적화, 품질 검증, 릴리즈
- 성능, 품질: Latency, Memory, MIPS, Buffer, Compatibility Analysis, Unit/Regression Test, CI/CD, Build/Packaging/Release
- 언어, 플랫폼: C/C++, Java, Python, AAOS, Embedded Linux, Android, RTOS, Bare-metal
- 프레임워크, 도구: GStreamer, WebRTC, Audio Weaver, SigmaStudio
- 제품 도메인: Commercial Embedded, Automotive IVI, TWS, Mobile, Web, AI Edge, IoT
- 협업 경험: 개발, 테크 리딩, 기술 요구사항, 인터페이스 정의, 설계 문서, 코드 리뷰, 외부 협력사 연동 조율
