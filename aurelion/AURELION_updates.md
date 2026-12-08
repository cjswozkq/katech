# dSPACE AURELION 업데이트 내역

조회일: 2026-12-08 (출처: dspace.com)

## 다운로드 페이지 현황 (2026-11-04 갱신)
| 버전 | 지원 dSPACE Release | 최소 유지보수(SMS) 종료일 |
| --- | --- | --- |
| **26.3.1** | 2024-A ~ 2026-B | 2026-08-31 — ⚠️ **다운로드 일시 중단 (2026-11-20)** |
| 26.2 | 2024-A ~ 2026-A | 2026-05-31 |
| 26.1 | 2024-A ~ 2026-A | 2026-02-28 |
| 25.4.1 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.4 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.3 | 2023-A ~ 2025-B | 2025-08-31 |
| 25.2 | 2023-A ~ 2025-A | 2025-05-31 |
| 25.1 | 2023-A ~ 2025-A | 2025-02-28 |

※ 26.3 뉴스 페이지에는 SMS 유효기간 "최소 2026-09-30까지"로 기재되어 다운로드 페이지(2026-08-31)와 차이가 있음.
※ 상세 changelog(버그 수정 등)는 mydSPACE 로그인 필요 — 조회 불가.

## AURELION 26.3 (최신, Release 2026-B 지원)
- **시뮬레이션 체인 전반의 일관된 환경 조건**: ASAM OpenSCENARIO / ModelDesk 시나리오의 환경 조건(날씨 등)을 ASM 시뮬레이션과 직접 동기화. 테스트 케이스 간·런타임 중 변경 가능, 카메라/레이더/라이다/초음파 센서 데이터에 일관 적용.
- **운전자 모니터링(DMS) 확장**: AURELION Manager에서 DMS 설정 간편화, Euro NCAP 대응 액세서리·애니메이션 추가(마스크, 흡연 등), 캐릭터 재질 고해상도화.
- **AI-Ready 툴체인**: AURELION Manager 및 Traffic Virtualizer용 **MCP Server** 추가 → AI 기반 시나리오 설정·시뮬레이션 검사·워크플로 자동화.
- **고현실감 야간 주행**: 물리 기반 광원 파라미터화, 재귀반사 재질 응답, light banding 효과, 가로등·전조등과 3D 환경 상호작용 개선.
- **OpenDRIVE 주차 공간·객체 마킹 자동 생성**: 3D 환경 자동 생성이 ASAM OpenDRIVE의 parking space / object marking 지원.

## AURELION 26.2
- Driver Monitoring: 물리 기반 IR 카메라 센서(별도 라이선스), 운전석 애니메이션 캐릭터(집중/하품/졸음/대화), gaze point 설정된 기본 차량, 데모 시나리오, 자동화 API 확장
- 센서 모델: 광원 rolling shutter 시뮬레이션, 레이더 fading 개선, 라이다 SNR 기반 거리 노이즈 모델, 초음파 후처리 데모
- 3D 콘텐츠: 스페인 교통표지(ISA) 지원
- OpenSCENARIO: 사용성 개선, "Biking" 차선(적색 아스팔트), 커스텀 GLB 에셋
- UI/자동화: 동기화 시스템·시나리오 정보 표시, ModelDesk 도로/시나리오 표시, GPU/디스플레이 표시, 센서 설정 파일 편집 개선, Web API 이전 완료, GLB 동기화 성능 개선

## 출처
- https://www.dspace.com/en/inc/home/news/aurelion-new-version-263.cfm
- https://www.dspace.com/en/inc/home/news/aurelion-new-version-262.cfm
- https://www.dspace.com/en/inc/home/support/patches/prddl/aurelion-download.cfm
- https://www.dspace.com/en/inc/home/support/patches/prddl/aurelion-download/aurelion-changelogs.cfm
