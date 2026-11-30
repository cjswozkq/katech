# dSPACE AURELION 업데이트 내역

조회일: 2026-11-30 (출처: dSPACE 공식 홈페이지)

- 다운로드 페이지: https://www.dspace.com/go/aurelion-download (페이지 갱신일 2026-11-04)
- 체인지로그(상세, mydSPACE 로그인 필요): https://www.dspace.com/en/inc/home/support/patches/prddl/aurelion-download/aurelion-changelogs.cfm

## ⚠️ 최신 상태

- **AURELION 26.3.1** — 다운로드 페이지에 **"Temporarily disabled, 2026-11-20"** (일시적 배포 중단)으로 표시됨.
  - 지원 Release: 2024-A ~ 2026-B / 최소 유지보수(SMS) 만료일: 2026-08-31
  - 기존 26.3 항목은 목록에서 26.3.1로 대체됨. 중단 사유는 공개 페이지에 없음(체인지로그는 로그인 필요).
- **AURELION 26.3** — 2026-10-20 다운로드 공개 (Support News)

## 버전 목록 (다운로드 페이지 기준)

| 버전 | 지원 dSPACE Release | 최소 유지보수 만료일 |
|---|---|---|
| 26.3.1 (일시 중단, 2026-11-20) | 2024-A ~ 2026-B | 2026-08-31 |
| 26.2 | 2024-A ~ 2026-A | 2026-05-31 |
| 26.1 | 2024-A ~ 2026-A | 2026-02-28 |
| 25.4.1 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.4 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.3 | 2023-A ~ 2025-B | 2025-08-31 |
| 25.2 | 2023-A ~ 2025-A | 2025-05-31 |
| 25.1 | 2023-A ~ 2025-A | 2025-02-28 |

## AURELION 26.3 주요 기능
https://www.dspace.com/en/inc/home/news/aurelion-new-version-263.cfm

- **시뮬레이션 체인 전반의 환경 조건 일관성**: ASAM OpenSCENARIO / ModelDesk 시나리오에 정의된 ASM 환경 조건(날씨 등)과 직접 동기화, 런타임 중 변경 가능. 카메라·레이더·라이다·초음파 센서 데이터에 동일하게 반영.
- **Driver Monitoring 확장**: AURELION Manager에서 DMS 설정 간편화, Euro NCAP 대응용 신규 액세서리/애니메이션(마스크, 흡연 등), 캐릭터 재질 고해상도화, IR 카메라 지원 확장.
- **AI-Ready 툴체인**: AURELION Manager 및 Traffic Virtualizer용 **MCP Server** 추가 → AI 기반 시나리오 셋업, 시뮬레이션 점검, 워크플로 자동화.
- **고현실성 야간 주행 시뮬레이션**: 물리 기반 광원 파라미터, 재귀반사(retroreflective) 재질, light banding 효과, 가로등·전조등과 3D 환경 상호작용 개선.
- **OpenDRIVE 주차면/노면 표시 자동 생성**: ASAM OpenDRIVE 파일의 parking space, object marking 기반 3D 환경 자동 생성.
- 기타(Support News 요약): 레이더 반사 모델 개선, 차량 조명·날씨 효과 최적화.

## AURELION 26.2 주요 기능
https://www.dspace.com/en/inc/home/news/aurelion-new-version-262.cfm

- **AURELION Driver Monitoring 도입**: 물리 기반 IR 카메라 센서(별도 라이선스), 운전석 착석 애니메이션 캐릭터(집중/하품/졸음/대화 등), 시선(gaze point) 설정된 기본 차량, 데모 시나리오, 완전 자동화용 API 확장.
- **센서 모델**: 광원 rolling shutter 시뮬레이션, 레이더 fading 개선, 라이다 SNR 기반 거리 노이즈 모델, 초음파 후처리 데모.
- **3D 콘텐츠**: 스페인 교통표지(ISA) 지원.
- **OpenSCENARIO**: 사용성 개선, "Biking" 차선(적색 아스팔트) 지원, 커스텀 GLB 에셋 사용.
- **UI/자동화**: 동기화 시스템·시나리오, ModelDesk 도로/시나리오, GPU·디스플레이 정보 표시, 센서 설정 파일 편집 개선, AURELION Manager Web API 이전 완료, 커스텀 GLB 동기화 성능 개선.
