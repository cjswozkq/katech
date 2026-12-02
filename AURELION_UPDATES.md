# dSPACE AURELION 업데이트 내역

조회일: 2026-12-02 · 출처: dSPACE 공식 홈페이지 (https://www.dspace.com/go/aurelion-download)

> ⚠️ **주의:** 다운로드 페이지 기준 **AURELION 26.3.1 배포가 "일시 중단(Temporarily disabled, 2026-11-20)"** 상태입니다.
> 상세 Changelog(버그 수정 목록 등)는 mydSPACE 로그인이 필요해 공개 범위 내에서만 정리했습니다.

## 버전 목록 (다운로드 페이지)

| 버전 | 상태 | 지원 dSPACE Release | 최소 필요 SMS 만료일 |
|---|---|---|---|
| **26.3.1** | 일시 중단 (2026-11-20) | 2024-A ~ 2026-B | 2026-08-31 |
| 26.2 | 배포 중 | 2024-A ~ 2026-A | 2026-05-31 |
| 26.1 | 배포 중 | 2024-A ~ 2026-A | 2026-02-28 |
| 25.4.1 | 배포 중 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.4 | 배포 중 | 2023-A ~ 2025-B | 2025-11-30 |
| 25.3 | 배포 중 | 2023-A ~ 2025-B | 2025-08-31 |
| 25.2 | 배포 중 | 2023-A ~ 2025-A | 2025-05-31 |
| 25.1 | 배포 중 | 2023-A ~ 2025-A | 2025-02-28 |

## AURELION 26.3 (2026-10-20 다운로드 공개, 26.3.1 페이지 2026-11-04 갱신)

시뮬레이션 환경·워크플로우·유스케이스 통합 강화.

- **시뮬레이션 체인 전반의 환경조건 일관성** – ASM 시뮬레이션(ASAM OpenSCENARIO / ModelDesk 시나리오)의 환경조건과 직접 동기화. 테스트 케이스 간, 런타임 중 환경조건 변경 가능. 카메라·레이더·라이다·초음파 센서 데이터에 동일 조건 반영.
- **운전자 모니터링(DMS) 시뮬레이션 확장** – AURELION Manager에서 DMS 셋업 구성 용이. Euro NCAP 대응 액세서리/애니메이션(마스크, 흡연 등) 추가, 캐릭터 재질 해상도 향상, IR 카메라 지원 확장.
- **AI-Ready 툴체인** – AURELION Manager 및 Traffic Virtualizer용 **MCP Server** 추가 (AI 기반 시나리오 셋업·검사·자동화).
- **고현실감 야간주행 시뮬레이션** – 물리 기반 조명 파라미터, 재귀반사(retroreflective) 재질, light banding 효과, 가로등/전조등 상호작용 개선.
- **OpenDRIVE 주차면·노면 표시 자동 생성** – 3D 환경 자동 생성 기능이 ASAM OpenDRIVE의 parking space / object marking 지원.
- 기타: 레이더 반사 모델 개선, 차량 조명·기상 효과 최적화.
- 필요 SMS: 2026-09-30까지 유효 (뉴스 기준) / 다운로드표 기준 2026-08-31.

## AURELION 26.2

- 운전자 상태(피로·주의분산) 시뮬레이션 → DMS/OMS 안전시스템 테스트
- IR 카메라 통합, 애니메이션 운전자 캐릭터
- OpenSCENARIO 워크플로우 추가 기능, 센서 모델 업데이트
- 자동화용 Web API, UI 사용성 개선

## AURELION 26.1

- OpenSCENARIO 시뮬레이션 지원 및 시나리오 검증 도구
- ASM Bike Dynamics 모델 애니메이션, 신규 3D 에셋, dSPACE Car 와이퍼
- 동적 에셋 임포트, 신호등 제어
- 레이더 센서 모델·WebAPI 업데이트, UI 사용성 개선

## AURELION 25.4 / 25.4.1

- 동적 Global Illumination(프리뷰) – 간접광/반사 시뮬레이션 정확도 향상
- 렌더링 안정성(깜빡임·조명·재질), bloom 개선, 어안 카메라·GT 후처리 안정화
- AURELION Manager / 멀티 GPU / OpenX 워크플로우 동기화·안정성 강화
- 성능·메모리 최적화, 에셋/씬 다수 수정, 로깅 기술 업데이트

## 참고 링크
- 다운로드: https://www.dspace.com/en/pub/home/support/patches/prddl/aurelion-download.cfm
- Changelog(로그인 필요): https://www.dspace.com/en/pub/home/support/patches/prddl/aurelion-download/aurelion-changelogs.cfm
- 26.3 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-263.cfm
- 26.2 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-262.cfm
- 26.1 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-261.cfm
- 25.4 뉴스: https://www.dspace.com/en/pub/home/news/aurelion-new-version-254.cfm
