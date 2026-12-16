# =====================================================================
# 12.08 ~ 12.11 — 현장 사진(12.08 포스터, 12.11 워크숍) + 공개 자료(12.09·12.10 논문 그림)
P2 = "/tmp/claude-0/s/383085449531/scratchpad/rep/photos2/"


def photos(s, names, y=1.72, h=2.5, maxw=9.1, gap=0.2, name="현장 사진"):
    from PIL import Image as _I
    rs = [_I.open(P2 + n).size[0] / _I.open(P2 + n).size[1] for n in names]
    tot = sum(rs) * h + gap * (len(names) - 1)
    if tot > maxw:
        h = (maxw - gap * (len(names) - 1)) / sum(rs)
        tot = maxw
    x = (10 - tot) / 2
    for n, r in zip(names, rs):
        picture(s, P2 + n, x, y, w=r * h, h=h, name=name)
        x += r * h + gap
    return y + h + 0.15


def talk_slide(title, head, info, imgs, items, notes=None, hsize=16, h=2.5, img_name="현장 사진"):
    s = content_slide(title, notes)
    header(s, head, 0.25, 1.02, size=hsize)
    meta(s, info, 0.5, 1.4)
    y = photos(s, imgs, h=h, name=img_name)
    header(s, "주요 내용", 0.25, y + 0.02, size=14)
    bullets(s, items, 0.45, y + 0.4, 9.1, 6.95 - (y + 0.4), size=10.5, ln=112, before=2.5)
    return s


# ---------------------------------------------------------------------
# 4. 12.08 (화) Poster Sessions — 현장 사진
D2 = "4. 12.08 (화) Poster Sessions"
talk_slide(D2, "CodecSplat: Ultra-Compact Latent Coding for Feed-Forward 3D Gaussian Splatting",
           "Sydney Poster Session 2 · 17:00 – 20:00 · Hall 1 – 4 · Sun Yat-sen Univ. · Pengcheng Lab · Peking Univ.",
           ["c_267769e6.jpg"], [
               "Feed-forward 3D Gaussian Splatting은 장면을 빠르게 복원하지만, 출력되는 dense Gaussian이 커서 저장·전송 부담이 큼",
               "Gaussian을 만든 뒤 압축하는 기존 post-hoc 방식 대신, Gaussian을 생성하는 **2D latent feature를 먼저 압축**(quantization · entropy coding)하고 decoder에서 Gaussian을 복원함",
               "압축 feature와 camera parameter를 하나의 bitstream으로 저장하며, 하나의 모델이 rate control(λ)로 여러 압축률을 지원함",
               "DL3DV 기준 장면당 20 ~ 108 KiB(PSNR 23.6 ~ 26.4 dB)로 DepthSplat + PNG(11,942 KiB) 대비 수백 배 작고, encode/decode 약 0.27 s로 빠름",
               "카메라 기반 3D 장면 표현을 경량 bitstream으로 다룰 수 있어, 시뮬레이션 자산과 검증용 영상 데이터 관리에 참고 가능함",
           ], hsize=14, h=2.6)
talk_slide(D2, "Learning to See Through Language (ProbeBench · SLIM)",
           "Sydney Poster Session 1 · 10:00 – 13:00 · Hall 1 – 4 · Stanford University",
           ["c_599dc40c.jpg"], [
               "MLLM 학습(이미지-텍스트 next-token prediction)이 내부 시각 표현을 실제로 개선하는지, 언어 정렬에만 맞추는지를 체계적으로 분석함",
               "**ProbeBench** : MLLM을 visual foundation model로 보고 vision encoder · projector · LLM 단계별 feature를 경량 probe로 평가함 (segmentation, depth, normal, correspondence)",
               "MLLM 학습은 semantic task 성능을 높이지만 depth 같은 geometric task는 저하되는 경우가 많고, vision encoder feature가 대체로 가장 강함",
               "LM 크기를 키우면 시각 표현도 개선되며, 단계별 feature를 결합하는 **SLIM**(spatial latents)이 단일 단계보다 우수하고 token pruning 후에도 성능이 유지됨",
               "VLM 기반 인지 모델 도입 시 의미 인식과 거리·형상 추정 성능을 분리해서 검증할 필요가 있음",
           ], hsize=15, h=2.6)
talk_slide(D2, "Early Failure Detection and Intervention in Video Diffusion Models",
           "Sydney Poster Session 1 · 10:00 – 13:00 · Hall 1 – 4 · POSTECH · KAIST",
           ["c_a839a650.jpg"], [
               "Text-to-video diffusion은 생성이 실패하면 처음부터 다시 생성해야 해 시간·비용 낭비가 큼 → 생성 도중 실패를 조기에 탐지하고 개입하는 파이프라인을 제안함",
               "중간 latent를 RGB로 바꾸는 **L2R converter**(0.059M params, 19.7 ms)로 원래 VAE decoder(123.4M, 3,990 ms) 대비 202배 빠른 실시간 검사(39.2 ms/step)를 구현함",
               "영상 품질 지표가 생성 초기에 수렴한다는 관찰에 기반해, text-video alignment score가 임계값 미만이면 실패로 판정함",
               "실패 원인을 진단해 1-frame 주입(temporal 문제) 또는 VLM 피드백으로 prompt를 수정(prompt 문제)한 뒤 조기에 재시작함",
               "재생성 대비 약 2.5배 적은 추가 시간으로 동등 이상의 품질(VBench)을 얻어, 생성형 시뮬레이션 데이터의 품질 관리·연산 절감에 참고 가능함",
           ], hsize=15, h=2.6)

# ---------------------------------------------------------------------
# 5. 12.09 (수) — NeurIPS 공개 자료(발표 슬라이드 · 포스터)
D3 = "5. 12.09 (수) Oral · Poster Sessions"
FIG = "NeurIPS 공개 자료"
talk_slide(D3, "Quantized Reasoning Models Think They Need to Think Longer, but They Do Not",
           "Orals 2A LLM Training, Scaling & Efficient Reasoning · 16:00 · TikTok Entertainment Center · Meta FAIR",
           ["nq_p12.png", "nq_p21.png"], [
               "양자화는 on-device 배포를 넘어 대형 모델의 학습·배포 전 과정에 쓰이고 있으나(FP8 · NVFP4 등), 추론 모델에서는 토큰당 비용뿐 아니라 **추론 길이**가 실제 비용을 결정함",
               "DeepSeek-R1-Distill-Qwen-1.5B(MATH) 기준 AWQ 3-bit 양자화 시 정확도는 85.6% → 47.0%로 떨어지고, CoT 길이는 5,156 → 23,344 토큰으로 4배 이상 늘어남",
               "실패 원인은 계산 오류가 아니라 정답을 찾은 뒤에도 “Wait”, “But” 등으로 재검토를 반복하는 **overthinking**이며, 이 토큰은 next-token entropy가 높은 위치에서 양자화 영향을 크게 받음",
               "학습 없이 overthinking 토큰 50개에 logit penalty를 주어 AWQ 3-bit에서 정확도 47.0 → 61.2%, 길이 23.4K → 12.9K로 개선함 (CoT 12 ~ 23% 단축, 정확도 유지 또는 향상)",
               "가속기용 저비트 양자화 모델은 정확도와 함께 추론 길이(지연·전력)까지 평가 항목에 포함해야 함",
           ], notes="자료 : NeurIPS 2026 공개 발표 슬라이드 (neurips.cc/virtual/2026/oral/151669)", hsize=13, h=2.45, img_name=FIG)
talk_slide(D3, "OccStress: Stress-Testing the 4D Occupancy Forecasting Chain",
           "Sydney Poster Session 3 · 10:00 – 13:00 · Hall 1 – 4 · Hunan Univ. · Horizon Robotics · Oxford · KIT · ETH Zürich",
           ["no_poster.jpg", "no_find.jpg"], [
               "카메라·LiDAR → 3D occupancy 인지 → 4D occupancy 예측(world model)으로 이어지는 체인에서, 입력 오류가 미래 예측에 어떻게 전파되는지 검증하는 stress-test 벤치마크임",
               "21개 corruption 계열(안개·눈·저조도·motion blur·frame loss·beam loss·crosstalk 등) · 61개 severity 설정 · 10,827개 temporal anchor를 nuScenes · Waymo · CARLA에서 구성함",
               "Upstream track(센서 오류 → 인지 모델 경유)과 Manual track(occupancy 상태 직접 변형)으로 인지 오류와 예측 모델 자체의 민감도를 분리하고, 현재·최근·과거 프레임 중 어디에 오류를 넣는지에 따라 영향을 비교함",
               "현재 프레임 오류가 가장 치명적이며, clean mIoU가 높다고 corruption 하의 성능 저하가 작지 않고, 오류 원천에 따라 모델 순위가 뒤바뀜",
               "MILS · HIL 검증 시 clean 정확도만이 아니라 센서 열화 조건과 오류 주입 시점을 체계적으로 바꾸는 stress test 설계에 직접 참고 가능함",
           ], notes="자료 : NeurIPS 2026 공개 포스터 (neurips.cc/virtual/2026/poster/139118)", hsize=16, h=2.45, img_name=FIG)
talk_slide(D3, "BEVCA: Physical Camouflage against Multi-View BEV-based 3D Perception",
           "Sydney Poster Session 4 · 17:00 – 20:00 · Hall 1 – 4 · Harbin Institute of Technology (Shenzhen) · Zhejiang Univ.",
           ["nb_p2.png", "nb_p6.png"], [
               "자율주행에서 널리 쓰이는 multi-view BEV 3D 인지 모델이 차량 외장 위장 텍스처(adversarial camouflage)에 얼마나 취약한지 검증한 연구임",
               "기존 공격은 단일 시점 2D 검출기 대상이었으나, BEVCA는 6개 카메라에 동시에 보이는 하나의 텍스처를 multi-view neural rendering과 BEV feature 기반 loss로 최적화함",
               "BEVFormer-Base에서 최적화한 텍스처가 다른 BEV 검출·segmentation 모델에도 전이되어 Car AP 0.618 → 0.191 등 평가한 8개 모델 모두에서 가장 낮은 성능을 유발함",
               "실제 Audi 차량에 텍스처를 입혀 6대 카메라로 촬영한 물리 실험에서 평균 black-box 공격 성공률 51.18%(기존 CNCA 대비 크게 높음)를 보임",
               "카메라 기반 인지 모델 검증 시 물리적 텍스처·외관 변화에 대한 강건성 시험 항목이 필요함을 보여줌",
           ], notes="자료 : NeurIPS 2026 공개 발표 슬라이드 (neurips.cc/virtual/2026/poster/155996)", hsize=16, h=2.45, img_name=FIG)

# ---------------------------------------------------------------------
# 6. 12.10 (목) — NeurIPS 공개 자료(발표 슬라이드 · 포스터)
D4 = "6. 12.10 (목) Oral · Poster Sessions"
talk_slide(D4, "Mitigating Confidence Miscalibration in Open-World Semi-Supervised Learning",
           "Orals 3E Uncertainty Quantification & Calibration · 16:00 · Parkside 1 · Shanxi University",
           ["nm_p4.png", "nm_p6.png"], [
               "적은 수의 known class 라벨로 known · novel class가 섞인 데이터를 분류하는 open-world 환경에서는, 모델이 known class에 치우쳐 틀린 예측을 높은 확신도로 내는 **confidence miscalibration**이 발생함",
               "고정된 confidence threshold를 쓰면 낮게 잡을 때 오분류가, 높게 잡을 때 novel class 누락이 생기는 문제가 있음",
               "OpenMCM은 known class의 판별 정보를 novel class 공간으로 옮기는 C⁴ 알고리즘(OT mapping)과 class별 threshold를 동적으로 정하는 CATC 전략을 제안함",
               "두 분포의 후보 집합을 Jaccard 유사도로 결합하는 HRPF로 신뢰도 높은 pseudo-label만 사용하며, CIFAR-10/100 · ImageNet-100에서 전체 정확도 95.2 / 69.1 / 86.9%(기존 대비 +0.8 / +2.3 / +1.6)를 달성함",
               "미학습 객체가 등장하는 주행 환경에서 인지 모델의 과신을 줄이는 class별 확신도 보정 기법으로 참고 가능함",
           ], notes="자료 : NeurIPS 2026 공개 발표 슬라이드 (neurips.cc/virtual/2026/oral/153398)", hsize=13, h=2.45, img_name=FIG)
talk_slide(D4, "Bayesian Backprop as Belief Propagation: Single-Pass Predictive Uncertainty",
           "Sydney Poster Session 6 · 17:00 – 20:00 · Hall 1 – 4 · Air Force Research Laboratory (AFRL)",
           ["nbb_p3.png", "nbb_p7.png"], [
               "Deep ensemble · MC dropout 등 강력한 불확실성 추정 기법은 여러 번의 forward pass가 필요해, 실시간 서비스·임베디드 환경에서 비용이 큼",
               "**Bayesify** : 기존 신경망의 가중치를 Gaussian belief로, activation을 평균·분산 moment로 바꿔 한 번의 forward pass로 posterior-predictive 불확실성을 계산함",
               "학습은 역전파를 belief propagation(EP)으로 해석해 moment correction으로 수행하며, dense · conv · residual · adapter 모듈에 wrapper 형태로 적용 가능함",
               "WRN-28-10(CIFAR-10/100 OOD) 기준 ECE 2.5 → 1.7%(temperature scaling 대비 32% 감소), OOD AUROC 0.87로 ensemble(0.88)에 근접하면서 예측 시간은 ensemble 대비 1.45배, MC dropout 대비 5.52배 빠름",
               "AI 가속기 탑재 인지 모델에서 추가 연산을 최소화한 불확실성 모니터링 방안으로 검토 가치가 있음",
           ], notes="자료 : NeurIPS 2026 공개 발표 슬라이드 (neurips.cc/virtual/2026/poster/154383)", hsize=13, h=2.45, img_name=FIG)
talk_slide(D4, "CausalDriveBench: Evaluating Causal Reasoning in VLA Models for Autonomous Driving",
           "Sydney Poster Session 6 · 17:00 – 20:00 · Hall 1 – 4 · Fast Code AI · Renesas Electronics · IIT Delhi",
           ["ncd_poster.jpg", "ncd_find1.jpg"], [
               "주행 VLA 모델이 trajectory와 함께 내놓는 자연어 reasoning이 실제 장면의 인과 구조를 반영하는지 검증하는 벤치마크임",
               "nuScenes 850개 장면을 causal scene graph로 만들고 객체를 active · dormant · distractor로 구분해, 눈에 보이는 객체와 인과적으로 중요한 객체를 분리함",
               "Pearl's Causal Hierarchy(R0 ~ R3)에 걸친 검증된 QA 7,285개와 대안 trajectory 1,000개로 구성하며, 사람 검수와 감사(오류율 0.82%)를 거침",
               "13개 모델 중 최고 70.6%(Cosmos-Reason2), 4개는 random(45.8%) 이하이며, 같은 backbone도 주행 fine-tuning 후 2.3 ~ 33.7 pp 하락함",
               "causal QA 정확도와 trajectory 오차는 무상관(r = −0.1)으로, 언어 설명과 실제 주행 계획이 분리되어 있어 설명 기반 안전성 판단에 주의가 필요함",
           ], notes="자료 : NeurIPS 2026 공개 포스터 (neurips.cc/virtual/2026/poster/139161)", hsize=13, h=2.45, img_name=FIG)

# ---------------------------------------------------------------------
# 7. 12.11 (금) Workshop — 현장 사진
D5 = "7. 12.11 (금) Workshop"
WS = "World Models in Physical AI · Challenge Results I · 10:30 – 11:10 · C4.1"
talk_slide(D5, "NVIDIA AV Data Challenges — Physical AI Data and Tools",
           WS + " · José M. Álvarez (NVIDIA)",
           ["c_98c4e3ee.jpg", "c_40965ab0.jpg"], [
               "Physical AI의 발전은 실제 주행 데이터에 좌우되며, 드문 주행 상호작용은 대부분의 연구기관이 fleet 규모로 수집하기 어려움",
               "NVIDIA는 Physical AI AV Dataset(1,700시간, 20초 클립 약 306K개, 25개국 2,500개 이상 도시, 주야간·다양한 기상)을 공개함",
               "공개 데이터 → Curate & search(Cosmos) → Reconstruct & generate(NuRec · Cosmos) → Train(Alpamayo) → Evaluate & improve(AlpaSim · AlpaGym)의 개발 루프를 제시하며, 평가 실패가 다음 데이터 선택을 이끄는 구조임",
               "이를 측정하는 3개 챌린지 : Retrieve scenarios(AV Causal Scenario Retrieval) · Explain an event(AV Reasoning) · Evaluate a policy(AlpaSim Closed-Loop)",
               "보조 annotation도 함께 공개 : CoC labels 1,740 clips · CASCADE 2,066 clips · NuRec 1,601 scenes · Foundation4D 1,253 clips",
           ], hsize=16)
talk_slide(D5, "AV Causal Scenario Retrieval Challenge — 카카오모빌리티 · 고려대 우승",
           WS + " · NVIDIA",
           ["c_75eaa5a7.jpg", "c_8a7d3d9f.jpg"], [
               "자연어 질의(예 : 보행자가 지나가서 ego 차량이 정지한 클립)에 맞는 주행 클립을 찾아 순위를 매기는 과제로, held-out 1,773개 질의 · 673개 클립을 A100 1장으로 6시간 내 오프라인 처리해야 함",
               "난이도 3축 : semantic grounding(행위자·행동·상태), relational composition(공간·시간 순서·인과·부정), scalable verification(119만 개 query-clip 쌍)",
               "정답은 CASCADE(2,066개 클립, graph element 34K+, timed action 8.6K, causal link 3.7K, 100% 사람 annotation)와 사람 검수로 구축함",
               "**카카오모빌리티 · 고려대 팀(Atom2Jev, Yongjun Cho · Juyeong Hwang)**이 우승했으며, 서울 도심 로보택시 주행 데이터에서 드물고 모델 성능을 바꾸는 장면을 찾는 문제의식에서 출발함",
               "대규모 주행 로그에서 인과 조건을 만족하는 시나리오를 검색·선별하는 기술은 HIL · MILS 검증 시나리오 구성에 직접 활용 가능함",
           ], hsize=15)
talk_slide(D5, "AlpaSim E2E Closed-Loop Challenge — 네이버 · KAIST · 서울대 수상",
           WS + " · NVIDIA ASPIRE Group",
           ["c_16e04b91.jpg", "c_c95fe1d4.jpg"], [
               "NVIDIA AlpaSim에서 주행 정책을 closed-loop로 평가하는 챌린지로, PAI-AV · nuPlan 2개 트랙으로 운영됨",
               "수상 : PAI-AV 1위 **네이버**(AlpaEngine, Alpamayo 1.5 on-policy fine-tuning) · 혁신상 **KAIST AXE Lab** / nuPlan 1위 SMART(SymPhi) · 혁신상 **서울대 nuVAIL**",
               "KAIST : 300,000개 클립 중 규칙·scene embedding·VLM으로 드문 1,400개를 선별하고, 충돌·도로 이탈 후보를 거르는 feasibility gate로 open-loop score 0.9297 → 0.9589",
               "KAIST : imitation만으로는 closed-loop에서 drift가 발생해 AlpaSim에서 PPO(LoRA 0.54M)를 적용, scene score 0.7628 → 0.8074, 충돌 3.63 → 3.40%, 이탈 12.47 → 8.16%",
               "SMART는 boundary-aware decoder로 도로 이탈 101 → 42건, 서울대는 privileged teacher(BC + closed-loop GRPO) 증류 구조를 사용해, 시뮬레이션 기반 closed-loop 평가·학습이 핵심 추세임",
           ], hsize=15)
talk_slide(D5, "Physical AI AV Reasoning Challenge · NVIDIA Halos",
           WS + " · NVIDIA",
           ["c_67bf18a9.jpg", "c_f5e07487.jpg"], [
               "AV Reasoning Challenge : 멀티카메라 클립과 이벤트 구간을 보고 근거 있는 인과 설명(예 : 보행자에게 양보)을 생성함 (260개 이벤트 · 199개 클립, AlpaJudge 평가)",
               "참가팀 Cygnet(Kaelan Yim) : Alpamayo · Qwen-Drive 등 fine-tuned VLM 5종에서 후보를 샘플링하고, AlpaJudge 점수 기반 MBR consensus로 설명을 선택함",
               "Cascade-QA로 주행 장면의 공간·시간·인과 추론을 비교한 결과, 최고 모델도 1단계 추론 66.0점에서 4단계 이상 26.1점으로 크게 하락함",
               "NVIDIA Halos 공개(github.com/NVIDIA/halos-safe) : 대시캠 영상을 AlpaSim 스트레스 테스트로 바꾸는 Scenario Transfer, 안전 이벤트를 자동 분류하는 Safety Reasoner, Safety Data Science",
               "실주행 영상 → 시뮬레이션 시나리오 → 자동 안전성 판정의 오픈 워크플로로, MILS · HIL 검증 체계와의 접목을 검토할 가치가 있음",
           ], hsize=16)

# =====================================================================
# 결론
s = content_slide("8. 결론 및 시사점")
header(s, "주요 동향", 0.25, 1.02)
bullets(s, [
    "**(평가 신뢰성)** 벤치마크 순위·답변을 숫자 하나로 믿지 않고, 데이터 구성·집계 방식 강건성(DS·RS)과 근거 강도, 불확실성을 함께 보고하는 흐름이 강화됨",
    "**(추론 효율화)** 불확실성 기반 조기 종료, 양자화 시 overthinking 억제, single-pass 불확실성 추정 등 정확도와 연산·지연을 함께 최적화하는 연구가 활발함",
    "**(UQ 실용화)** LM-Polygraph 등 평가 도구 표준화, class별 confidence calibration(OpenMCM), 한 번의 forward로 불확실성을 계산하는 Bayesify 등 실무 적용 단계로 진입함",
    "**(자율주행 검증)** 센서 열화 stress test(OccStress), 물리적 적대 텍스처(BEVCA), 인과 추론 평가(CausalDriveBench)와 함께 NVIDIA AlpaSim · Halos 등 closed-loop 평가 도구가 오픈소스로 공개됨",
    "**(국내 위상)** AV 챌린지에서 카카오모빌리티 · 고려대, 네이버, KAIST, 서울대가 수상하여 국내 자율주행 AI 연구 경쟁력을 확인함",
], 0.45, 1.42, 9.1, 2.35, size=10.5, ln=112, before=3)
header(s, "연구 활용 방안 (검토)", 0.25, 3.7)
table(s, [
    ["적용 분야", "활용 방향"],
    ["AI 가속기 탑재 모델 경량화", "양자화 시 정확도와 추론 길이(지연·전력)를 함께 평가하고, ensemble 대신 single-pass 불확실성 추정으로 연산 부담 절감"],
    ["MILS 검증환경 신뢰성 평가", "센서 열화 · 오류 주입 시점(OccStress), 외관 변화(BEVCA)를 stress test로 포함하고, 집계 방식을 바꿔도 결론이 유지되는지(DS·RS) 함께 보고"],
    ["불확실성 기반 안전 모니터링", "class별 confidence calibration과 single-pass 불확실성으로 인지 모델의 과신 구간을 표시하고 조기 종료 · 재검증 기준으로 활용"],
    ["시나리오 검색 · closed-loop 검증", "주행 로그에서 인과 조건 기반으로 시나리오를 검색하고, AlpaSim · Halos 등 오픈 도구로 closed-loop 평가 체계 구축을 검토"],
], 0.45, 4.15, 9.1, [2.6, 6.5], rowh=0.55, size=10, aligns=["l", "l"])

