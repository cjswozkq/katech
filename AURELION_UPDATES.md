# dSPACE AURELION 업데이트 내역

_확인일: 2026-12-11 · 출처: dspace.com (다운로드 페이지, 뉴스 페이지)_

## 최신 버전 현황
| 버전 | 상태 | 지원 dSPACE Release | 필요 유지보수(SMS) 만료일 |
|---|---|---|---|
| **26.3.1** | ⚠️ **일시적으로 다운로드 중단 (2026-11-20)** | 2024-A ~ 2026-B | 2026-08-31 이후 |
| 26.2 | 다운로드 가능 | 2024-A ~ 2026-A | 2026-05-31 이후 |
| 26.1 | 다운로드 가능 | 2024-A ~ 2026-A | 2026-02-28 이후 |
| 25.4.1 / 25.4 | 다운로드 가능 | 2023-A ~ 2025-B | 2025-11-30 이후 |
| 25.3 | 다운로드 가능 | 2023-A ~ 2025-B | 2025-08-31 이후 |

> 다운로드 페이지 최종 수정일: 2026-11-04. 상세 Changelog는 mydSPACE 로그인 필요.
> 참고: 26.3 뉴스 페이지는 SMS 유효기간을 "2026-09-30 이후"로 표기 (다운로드 표의 2026-08-31과 상이).

## AURELION 26.3 주요 신기능
- **환경 조건 일관성**: ASM 시뮬레이션(ASAM OpenSCENARIO / ModelDesk 시나리오)의 날씨·환경 조건과 직접 동기화. 런타임 중 변경 가능, 카메라/레이더/라이다/초음파 센서 데이터에 일관 적용.
- **운전자 모니터링(DMS) 확장**: AURELION Manager에서 DMS 구성 지원, Euro NCAP 대응 액세서리·애니메이션 추가(마스크, 흡연 등), 캐릭터 재질 해상도 향상.
- **AI-Ready 툴체인**: AURELION Manager 및 Traffic Virtualizer용 **MCP Server** 추가 — AI 도구 기반 시나리오 설정·시뮬레이션 점검·워크플로 자동화.
- **야간 주행 시뮬레이션 개선**: 물리 기반 광원 파라미터화, 재귀반사 재질 응답, light banding 효과, 가로등·전조등과 3D 환경 상호작용.
- **OpenDRIVE 주차 공간/오브젝트 마킹** 자동 3D 환경 생성 지원.

## AURELION 26.2 주요 내용
- AURELION Driver Monitoring: 물리 기반 IR 카메라 센서(별도 라이선스), 운전석 애니메이션 캐릭터, 시선점(gaze point) 설정, 자동화 API
- 센서 모델: 광원 rolling shutter, 레이더 fading 개선, 라이다 SNR 기반 거리 노이즈 모델, 초음파 후처리 데모
- 3D 콘텐츠: 스페인 교통표지(ISA) 지원
- OpenSCENARIO: 자전거 차선(적색 아스팔트), 커스텀 GLB 에셋
- UI/자동화: 동기화 시스템·시나리오 정보 표시, GPU/디스플레이 표시, 신규 Manager Web API로 이전 완료

## AURELION 26.1 주요 내용
- dSPACE Release 2026-A 지원, ASM Traffic OpenX 통합, OpenSCENARIO 검증 도구
- ASM 모델에서 신호등 상태 제어, ASM Bike Dynamics 애니메이션(신규 모터바이크+라이더 에셋)
- 신규 Manager Web API, Asset Importer 동적 에셋 임포트, 레이더 chirp group 설정, UI 개선

## 링크
- 다운로드/버전: https://www.dspace.com/go/aurelion-download
- 26.3 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-263.cfm
- 26.2 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-262.cfm
- 26.1 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-261.cfm
