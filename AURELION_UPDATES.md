# dSPACE AURELION 업데이트 내역

조회일: 2026-12-09 · 출처: dSPACE 공식 홈페이지 (News / Support News)

> 상세 Changelog(버그 수정 포함)는 mydSPACE 로그인 필요:
> https://www.dspace.com/en/inc/home/support/patches/prddl/aurelion-download/aurelion-changelogs.cfm (최종 갱신 2026-11-04)

## 최신 버전: AURELION 26.3 (다운로드 공개 2026-10-20)
지원 Release: 2024-A ~ 2026-B · SMS가 2026-09-30 이후까지 유효해야 사용 가능
- **환경 조건 일관성**: ASAM OpenSCENARIO / ModelDesk 시나리오의 환경 조건(날씨 등)과 ASM 시뮬레이션을 직접 동기화, 런타임 중 변경 가능 → 카메라·레이더·라이다·초음파 센서 데이터에 일관 반영
- **Driver Monitoring 확장**: AURELION Manager에서 DMS 구성 간소화, Euro NCAP 대응 액세서리/애니메이션 추가(마스크, 흡연 등), 캐릭터 머티리얼 고해상도화, IR 카메라 지원 확대
- **AI-Ready 툴체인**: AURELION Manager 및 Traffic Virtualizer용 **MCP Server** 추가 (AI 기반 시나리오 설정·시뮬레이션 점검·자동화)
- **야간 주행 시뮬레이션 개선**: 물리 기반 광원 파라미터화, 재귀반사 재질, light banding 효과, 가로등·전조등 상호작용
- **OpenDRIVE 환경 자동 생성 확장**: 주차 공간 및 object marking 생성 지원
- 기타: 레이더 반사 모델링 개선, 차량 조명·기상 효과 최적화
- 링크: https://www.dspace.com/en/inc/home/news/aurelion-new-version-263.cfm

## AURELION 26.2
- **AURELION Driver Monitoring 도입**: 물리 기반 IR 카메라 센서(별도 라이선스), 운전석 착석 애니메이션 캐릭터(집중/졸음/대화/하품 등), 기본 차량 시선(gaze) 포인트, 데모 시나리오, 자동화 API 확장
- **센서 모델**: 광원 rolling shutter 시뮬레이션, 레이더 fading 개선, 라이다 SNR 기반 거리 노이즈 모델, 초음파 후처리 데모
- **3D 콘텐츠**: ISA 스페인 교통표지 지원
- **OpenSCENARIO**: 사용성 개선, "Biking" 차선(적색 아스팔트), 커스텀 GLB 에셋
- **UI/자동화**: 동기화된 시스템·시나리오/ModelDesk 정보 표시, GPU·디스플레이 표시, 센서 설정파일 편집 개선, 잔여 기능 신규 Manager Web API 이관, 커스텀 GLB 동기화 성능 개선
- 링크: https://www.dspace.com/en/inc/home/news/aurelion-new-version-262.cfm

## AURELION 26.1
- dSPACE Release 2026-A 지원
- ASM Traffic OpenX 통합 → OpenSCENARIO 파일 기반 프로젝트 구성/시뮬레이션
- AURELION Manager에 OpenSCENARIO 검증 도구 추가
- OpenSCENARIO 프로젝트에서 ASM 모델 기반 신호등 상태 제어 및 시각화
- 신규/개선 AURELION Manager Web API
- ASM Bike Dynamics 애니메이션 + 신규 모터바이크(라이더 포함) 3D 에셋
- GPU별 디스플레이/ESI Unit 표시, 교회 에셋·dSPACE Car 와이퍼 등 에셋 추가
- AURELION Asset Importer를 통한 동적 에셋 임포트
- 레이더 detection 후처리 예제, chirp group 설정
- GUI 및 Traffic Virtualizer 사용성 개선
- 링크: https://www.dspace.com/en/inc/home/news/aurelion-new-version-261.cfm

## 참고
- 25.4: Pascal 세대 GPU 지원 중단 (https://www.dspace.com/en/pub/home/news/aurelion-new-version-254.cfm)
- 2026-12-09 기준 26.4 등 신규 버전 공지는 확인되지 않음 (Support News 최신 AURELION 항목: 26.3, 2026-10-20)
