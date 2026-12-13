# AOSP Framework 개발 공고 적합도 검토

## 판단

지원은 해볼 만하지만, **BSP, 보드 Bring up까지 직접 담당할 인력을 찾는다면 서류 통과 가능성은 높지 않음**. Android 오디오 Framework/HAL 분석, SDK 통합과 Android 월패드 Framework 개발 경험이 있으나, 자료상 AOSP Framework 코드 직접 수정 범위와 지속 기간은 충분히 입증되지 않는다. 채용팀이 Framework/플랫폼 통합 경험을 폭넓게 인정하면 검토될 여지는 있다. 실제 서류 통과율이나 확률은 공고만으로 산정할 수 없다.

| 공고 요건 | 현재 자료의 근거 | 판단 |
| --- | --- | --- |
| 4년제 학사 이상 | 광운대학교 컴퓨터소프트웨어학과 학사 | 충족 |
| 관련 업무 4년 이상 | 2009.12부터 임베디드, 플랫폼 소프트웨어 개발 | 충족 |
| Android Framework/AOSP 개발 | 2020.03-2021.03 Android 월패드 Framework, 시스템 앱 기능 개발, 2021.03-2021.09 AOSP Framework/Audio HAL 경로 분석, SDK 통합, 2026년 Qualcomm 기반 AAOS 헤드유닛 SDK 제공 및 고객 통합 이미지 검증 | 부분 부합. AOSP 본체 코드의 직접 수정 사항, 기간 확인 필요 |
| Software Architecture 설계 개발 | SDK Public API, 플랫폼별 통합 방식 설계, RS-485 Queue 구조 개선, 월패드 연동 설계 | 연관 경험 있음. 플랫폼 전체 아키텍처 소유 여부는 확인 필요 |
| Linux/Android Embedded Bring up | Linux/Android 제품 개발, SDK 포팅, 타깃 검증 | 보드 초기 Bring up 직접 수행 근거 없음 |
| BSP, Bootloader, TFM, OTA | 현재 자료에 직접 개발 사례 없음 | 근거 없음 |
| Embedded AI | GAP9 추론 SDK 통합, NVIDIA Tegra 기반 헤드유닛의 GStreamer GstBin 개발 | 부합 |

## 제출 전 확인하면 좋은 사실

- AOSP Framework 또는 Audio HAL의 **직접 수정한 모듈, 클래스, 인터페이스**, 적용 제품, 개발 기간
- SoC 신규 보드에서 커널, 드라이버, 디바이스 트리, 부트 체인까지 다룬 경험이 있는지
- AOSP 소스 빌드 환경 구축 경험의 범위: repo sync, lunch/target 설정, vendor 이미지, 빌드, 플래시, 디버깅 중 직접 수행한 부분
- OTA, Bootloader, TFM 경험이 실제 있다면 프로젝트와 본인 책임 범위

확인되지 않은 항목은 지원서에 경험으로 적지 않는다. 면접에서는 Framework 기능 개발과 Audio HAL 경로 분석, SDK 통합의 차이를 분명히 설명하는 편이 신뢰도에 유리하다.
