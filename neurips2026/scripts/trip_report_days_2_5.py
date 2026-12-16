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
# 5. 12.09 (수) Oral Sessions — 공개 논문 그림
D3 = "5. 12.09 (수) Oral Sessions"
FIG = "논문 그림"
talk_slide(D3, "Quantized Reasoning Models Think They Need to Think Longer, but They Do Not",
           "Orals 2A LLM Training, Scaling & Efficient Reasoning · 16:00 · TikTok Entertainment Center · Meta FAIR",
           ["quant_fig1.png"], [
               "추론 모델을 가속기에 배포할 때 쓰는 post-training quantization(PTQ)은 정확도를 낮추면서 chain-of-thought 길이는 오히려 늘림",
               "양자화 모델 실패의 최대 52%는 중간 단계에서 정답에 도달하고도 최종 답으로 내지 못하는 **overthinking error**임",
               "full-precision 대비 KL divergence가 큰 위치는 next-token entropy가 높고, 이 위치에서 “wait”, “but”, “alternatively” 같은 overthinking marker를 과도하게 샘플링함",
               "학습 없이 overthinking marker에 logit penalty만 주어 CoT 길이를 12 ~ 23% 줄이면서 정확도를 유지·개선함 (5개 모델 1.5B ~ 32B, 3개 양자화 방법, 5개 벤치마크), overthinking error는 최대 58% 감소",
               "가속기용 저비트 양자화 시 정확도뿐 아니라 추론 길이(지연·전력)까지 함께 평가해야 함",
           ], notes="그림 : arXiv 2606.00206 Figure 1", hsize=13, img_name=FIG)
talk_slide(D3, "Pruning and Distilling Mixture-of-Experts into Dense Language Models",
           "Orals 2A LLM Training, Scaling & Efficient Reasoning · 16:15 · TikTok Entertainment Center · KRAFTON · KAIST",
           ["moe_fig1.png"], [
               "MoE는 일부 expert만 활성화되지만 모든 expert 파라미터를 메모리에 올려야 해, on-device·단일 GPU 배포에 불리함",
               "학습된 MoE를 **완전한 dense 모델로 변환**하는 첫 체계적 프레임워크 : expert scoring·선택·grouping → dense FFN으로 concatenation → MoE teacher로부터 knowledge distillation",
               "7개 scoring × 5개 grouping × 2개 scaling 등 350개 조합(Qwen3-30B-A3B)을 비교한 결과 scoring이 가장 중요하며, diversity-aware scoring(D-optimal)이 일관되게 우수함",
               "같은 파라미터 수에서 dense-to-dense pruning 대비 평균 정확도 +6.3 pp, 학습 속도 1.6배 (DeepSeek-V2-Lite, GPT-OSS-20B에서도 확인)",
               "대형 MoE 모델을 차량용 AI 가속기의 메모리 제약에 맞는 dense 모델로 압축하는 실용적 경로로 참고 가능함",
           ], notes="그림 : arXiv 2605.28207 Figure 1", hsize=14, img_name=FIG)
talk_slide(D3, "Déjà View: Looping Transformers for Multi-View 3D Reconstruction",
           "Orals 2B 3D Reconstruction & Behavior Understanding · 16:15 · Darling Harbour Theatre · NVIDIA · ETH Zürich · U. Toronto",
           ["dv_teaser.png", "dv_method.png"], [
               "최근 feed-forward 3D 재구성 transformer는 10억 파라미터 이상으로 커지고 있으나, 연속된 layer가 사실상 유사한 연산을 반복한다는 관찰에서 출발함",
               "단일 transformer block을 K번 반복 적용(looped)해 카메라 pose와 depth를 점진적으로 정제하고, K를 추론 시 연산량 조절 knob으로 사용함",
               "117M 파라미터로 실내·실외·객체·**주행 장면** 등 5개 벤치마크에서 8 ~ 10배 큰 feed-forward 모델과 동등 이상의 성능을 보임",
               "같은 데이터·연산에서 step마다 다른 파라미터를 쓰는 변형보다 looped 구조가 우수해, 반복 자체가 다중 시점 3D 재구성에 좋은 inductive bias임을 보임",
               "연산 예산에 맞춰 품질을 조절하는 경량 구조로, AI 가속기 탑재 인지 모델 설계에 참고 가능함",
           ], notes="그림 : arXiv 2605.30215 Figure 1, 2", hsize=15, img_name=FIG)

# ---------------------------------------------------------------------
# 6. 12.10 (목) — 공개 논문 그림
D4 = "6. 12.10 (목) Oral · Poster Sessions"
talk_slide(D4, "probly: Uncertainty-Aware Machine Learning",
           "Orals 3E Uncertainty Quantification & Calibration · 15:45 · Parkside 1 · LMU Munich · MCML · DFKI",
           ["probly_fig2.png", "probly_explainer.png"], [
               "불확실성 정량화(UQ) 방법들이 서로 다른 라이브러리·프레임워크에 흩어져 있어 적용·비교가 어렵다는 문제를 해결하기 위한 Python 패키지임",
               "기존 모델을 가벼운 transformation으로 uncertainty-aware 모델로 변환함 (PyTorch · scikit-learn · Flax 지원)",
               "second-order distribution, credal set, conformal prediction 등의 표현을 지원하고, aleatoric · epistemic 불확실성을 분리해 정량화함",
               "같은 프레임워크로 selective prediction · OOD detection · active learning 벤치마크를 수행하며, 정답 자체가 분포인 first-order data 평가까지 포함함",
               "MILS 검증환경에서 인지 모델의 불확실성을 표준화된 방식으로 산출·비교하는 도구로 활용을 검토할 수 있음",
           ], notes="그림 : arXiv 2611.29762 Figure 1, 2", hsize=16, img_name=FIG)
talk_slide(D4, "CausalDriveBench: Evaluating Causal Reasoning in VLA Models for Autonomous Driving",
           "Sydney Poster Session 6 · 17:00 – 20:00 · Hall 1 – 4 · Fast Code AI · Renesas · IIT Delhi",
           ["cd_overview.png", "cd_pipeline.png"], [
               "주행 VLA 모델이 trajectory와 함께 내놓는 자연어 reasoning이 실제 장면의 인과 구조를 반영하는지 검증하는 벤치마크임",
               "nuScenes 기반 causal scene graph로 객체를 active · dormant · distractor로 구분해, 눈에 띄는 객체와 인과적으로 중요한 객체를 분리함",
               "Pearl's Causal Hierarchy 4단계(association · intervention · counterfactual · causal discovery)에 걸친 causal QA 7,285개와 counterfactual trajectory 1,000개로 구성됨",
               "13개 모델 평가 결과 최고 70.6%, 4개 모델은 random 이하이며, 주행 fine-tuning 후 causal QA가 2 ~ 34 pp 하락함",
               "causal QA와 trajectory 정확도는 통계적으로 무상관으로, 언어 설명과 실제 주행 계획이 분리되어 있어 설명 기반 안전성 판단에 주의가 필요함",
           ], notes="그림 : arXiv 2609.32157 Figure 1, 3", hsize=13, img_name=FIG)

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
    "**(추론 효율화)** 불확실성 기반 조기 종료, 양자화 시 overthinking 억제, MoE → Dense 압축 등 정확도와 연산·메모리를 함께 최적화하는 연구가 활발함",
    "**(UQ 실용화)** LM-Polygraph · probly 등 불확실성 산출·평가 도구가 표준화되고, aleatoric · epistemic 구분이 실무 적용 단계로 진입함",
    "**(자율주행 검증)** NVIDIA PAI-AV · CASCADE · AlpaSim · Halos 등 데이터–시뮬레이션–평가 루프가 오픈소스로 공개되고, closed-loop 평가와 인과 추론 평가가 핵심 과제로 부상함",
    "**(국내 위상)** AV 챌린지에서 카카오모빌리티 · 고려대, 네이버, KAIST, 서울대가 수상하여 국내 자율주행 AI 연구 경쟁력을 확인함",
], 0.45, 1.42, 9.1, 2.35, size=10.5, ln=112, before=3)
header(s, "연구 활용 방안 (검토)", 0.25, 3.7)
table(s, [
    ["적용 분야", "활용 방향"],
    ["AI 가속기 탑재 모델 경량화", "양자화 시 정확도와 추론 길이(지연·전력)를 함께 평가하고, MoE → Dense · looped 구조 등 메모리 효율 구조를 검토"],
    ["MILS 검증환경 신뢰성 평가", "시나리오 구성·집계 방식을 바꿔도 결론이 유지되는지(DS·RS) 함께 보고하고, 데이터가 부족한 조건은 결론을 보류"],
    ["불확실성 기반 안전 모니터링", "LM-Polygraph · probly 등으로 인지 모델 불확실성을 산출해 위험 구간 표시 · 조기 종료 · 재검증 기준으로 활용"],
    ["시나리오 검색 · closed-loop 검증", "주행 로그에서 인과 조건 기반으로 시나리오를 검색하고, AlpaSim · Halos 등 오픈 도구로 closed-loop 평가 체계 구축을 검토"],
], 0.45, 4.15, 9.1, [2.6, 6.5], rowh=0.55, size=10, aligns=["l", "l"])

