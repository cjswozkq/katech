# dSPACE AURELION 업데이트 내역 (확인일: 2026-11-28)

출처: dspace.com — [AURELION Download](https://www.dspace.com/go/aurelion-download) (페이지 갱신 2026-11-04), 각 버전 뉴스 페이지
※ 상세 Changelog 페이지는 mydSPACE 로그인이 필요해 본문은 확인 불가.

## ⚠️ 주의
- **AURELION 26.3.1**: 다운로드 페이지에 **"Temporarily disabled, 2026-11-20"** 로 표시됨 (일시 배포 중단). 지원 Release 2024-A ~ 2026-B, 필요 유지보수 종료일 2026-08-31 이후.

## 버전 목록
| 버전 | 지원 dSPACE Release | 최소 유지보수 종료일 |
|---|---|---|
| 26.3.1 (일시 중단) | 2024-A ~ 2026-B | 2026-08-31 |
| 26.3 | 2024-A ~ 2026-B | 2026-09-30 (뉴스 기준 SMS) |
| 26.2 | 2024-A ~ 2026-A | 2026-05-31 |
| 26.1 | 2024-A ~ 2026-A | 2026-02-28 |
| 25.4.1 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.4 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.3 | 2023-A ~ 2025-B | 2025-08-31 |
| 25.2 | 2023-A ~ 2025-A | 2025-05-31 |
| 25.1 | 2023-A ~ 2025-A | 2025-02-28 |

## 26.3 주요 기능 ([뉴스](https://www.dspace.com/en/pub/home/news/aurelion-new-version-263.cfm))
- **환경 조건 일관성**: ASM(OpenSCENARIO / ModelDesk 시나리오)의 날씨·환경 조건과 AURELION 직접 동기화, 런타임 중 변경 가능
- **운전자 모니터링 확장**: AURELION Manager에서 DMS 설정, 마스크·흡연 등 신규 액세서리/애니메이션(Euro NCAP 대응), 고해상도 캐릭터 머티리얼
- **AI-ready 툴체인**: AURELION Manager·Traffic Virtualizer용 **MCP Server** 추가
- **야간 주행 시뮬레이션 개선**: 물리 기반 광원 파라미터, 재귀반사 재질, light banding 효과
- **OpenDRIVE 주차면·객체 마킹** 자동 3D 환경 생성 지원

## 26.2 주요 기능 ([뉴스](https://www.dspace.com/en/pub/home/news/aurelion-new-version-262.cfm))
- AURELION Driver Monitoring: 물리 기반 IR 카메라 센서(별도 라이선스), 운전자 캐릭터(집중/졸음/대화 등), 시선점 설정 차량, 자동화 API
- 센서 모델: 광원 rolling shutter, 레이더 fading 개선, 라이다 SNR 기반 거리 노이즈, 초음파 후처리 데모
- 스페인 교통표지(ISA) 추가
- OpenSCENARIO: 자전거 차로(적색 아스팔트), 커스텀 GLB 에셋
- UI: 동기화 시스템/시나리오·ModelDesk 정보·GPU/디스플레이 표시, Web API 이관 완료, GLB 동기화 성능 개선

## 26.1 주요 기능 ([뉴스](https://www.dspace.com/en/pub/home/news/aurelion-new-version-261.cfm))
- Release 2026-A 지원, ASM Traffic OpenX 통합 및 OpenSCENARIO 검증 도구
- 신호등 상태 제어(ASM → AURELION), 신규 Manager Web API
- ASM Bike Dynamics 애니메이션 + 모터바이크/라이더 에셋
- GPU별 디스플레이/ESI Unit 표시, 와이퍼·교회 등 에셋, Asset Importer 동적 임포트
- 레이더 chirp group 설정·후처리 예제, GUI 및 Traffic Virtualizer 사용성 개선
