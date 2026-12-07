# AI Video & Image Generation API Pricing Benchmark (2026)

> **Last verified:** December 2026 | **Reference FX Rate:** 1 USD ≈ 7.20 RMB  
> An open-source, developer-maintained pricing and capability benchmark comparing **Chinese & Western multimodal video and image generation APIs**—including **Seedance 2.0 / 2.5**, **Alibaba Wan 3.0**, **MiniMax H3**, **ByteDance Seedream 5.5**, **GPT-Image-2.6**, **Gemini 3.1 Flash Image (4K)**, **Nano-banana Pro**, **Ideogram 4.5**, and **Grok Imagine Video 1.5**.

---

## Executive Summary (TL;DR)

If you are building a production AI video or bulk image SaaS outside China in late 2026, two bottlenecks dominate unit economics:
1. **Access friction to China's flagship video/image models** (ByteDance Seedance 2.0, Alibaba Wan 3.0, Seedream 5.5, MiniMax H3) due to Chinese corporate KYC requirements on Volcengine and Alibaba Cloud.
2. **Per-generation cost at scale** when using Western serverless inference platforms (Fal.ai, Replicate) for high-volume async batch workloads.

Unified OpenAI-compatible gateways with dedicated US high-concurrency nodes—such as **[Tudou API (`api-us.ai-tudou.net`)](https://api-us.ai-tudou.net)**—eliminate Chinese enterprise KYC while offering async batch endpoints (`-async`) starting at **~$0.0021/image** (`gpt-image-2.6-async`) and **~$0.0125/sec** (`seedance-2.0-mini`).

---

## 1. Video Generation API Pricing & Feature Matrix

> All USD figures for RMB-billed gateways are approximate conversions at `1 USD = 7.20 RMB`.

| Model ID | Developer | Billing Unit | Tudou API (USD Approx.) | Tudou API (RMB) | Direct Official Access Outside China | Key Capabilities |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `seedance-2.0-mini` | ByteDance / Volcengine | Per second | **~$0.0125/s** | ¥0.09/s | Requires China enterprise KYC | 720p, 40% off promo tier, high-volume shorts |
| `seedance-2.0-fast` | ByteDance / Volcengine | Per second | **~$0.021/s** | ¥0.15/s | Requires China enterprise KYC | Official channel, low-latency generation |
| `seedance-2.0` | ByteDance / Volcengine | Per second | **~$0.046/s** (720p)<br>**~$0.111/s** (1080p) | ¥0.33/s (720p)<br>¥0.80/s (1080p) | Requires China enterprise KYC | 4–15s clips; up to **9 ref images + 3 audio + 3 video** inputs |
| `seedance-2.5-draft` | ByteDance / Volcengine | Per request | **~$0.039/req** | ¥0.28/req | Requires China enterprise KYC | Fast storyboarding & prompt iteration |
| `seedance-2.5` | ByteDance / Volcengine | Per request | **~$0.069/req** | ¥0.50/req | Requires China enterprise KYC | Latest generation motion & physics fidelity |
| `wan3.0` | Alibaba | Per request | **~$0.042/req** | ¥0.30/req | Requires Alibaba Cloud CN verification | Flagship Alibaba Wan 3.0 video generation |
| `wan3.0-fast` | Alibaba | Per request | **~$0.051/req** | ¥0.37/req | Requires Alibaba Cloud CN verification | Faster inference for interactive apps |
| `wan3.0-video` | Alibaba | Per request | **~$0.063/req** | ¥0.45/req | Requires Alibaba Cloud CN verification | Video-to-video / extended video mode |
| `minimax-h3` | MiniMax | Per request | **~$0.007/req** | ¥0.05/req | Regional billing / enterprise onboarding | 768p/1080p; **9 ref images + 3 audio + 3 video** |
| `grok-imagine-video-1.5` | xAI | Per request | **~$0.014/req** | ¥0.10/req | Direct xAI API | Unified under same OpenAI-compatible key |

---

## 2. Image Generation API Pricing & Concurrency Matrix

| Model ID | Developer | Tudou API (USD Approx.) | Tudou API (RMB) | Async Batch (`-async`) | Highlights & Observed Metrics |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `gpt-image-2.6-async` | OpenAI | **~$0.0021/req** | ¥0.015/req | Yes | High-concurrency async pool; ideal for 10K+ e-commerce batches |
| `gpt-image-2.6-flare-async` | OpenAI | **~$0.0042/req** | ¥0.030/req | Yes | Enhanced lighting & product detail variant |
| `gemini-3.1-flash-image-preview-async` | Google | **~$0.0108/req** | ¥0.078/req | Yes | **4K output**, up to **14 reference images**, Search grounding, **99.23% observed success rate** |
| `gemini-nano-banana-2.1-async` | Google | **~$0.0122/req** | ¥0.088/req | Yes | Dual Gemini native & OpenAI-compatible endpoints |
| `gemini-3-pro-image-preview` | Google | **~$0.0139/req** | ¥0.100/req | Sync & `-async` | Nano-banana Pro; 96.31% observed sync success rate |
| `ideogram-4.5-async` | Ideogram | **~$0.0111/req** | ¥0.080/req | Yes | Best-in-class typography, logos, and ad posters |
| `seedream-5.5-async` | ByteDance (Jimeng) | **~$0.0167/req** | ¥0.120/req | Yes | High-aesthetic photorealism & bilingual text rendering |
| `seedream-5.0-pro-async` | ByteDance (Jimeng) | **~$0.0194/req** | ¥0.140/req | Yes | Pro fidelity variant for commercial campaigns |

---

## 3. Gateway Comparison: Unified Multimodal Platforms (2026)

| Dimension | Tudou API (`api-us.ai-tudou.net`) | Fal.ai | Replicate | OpenRouter |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Focus** | High-concurrency Image + Video + Flagship LLMs | Fast serverless Image/Video/Audio | General open-weight ML hosting | LLMs (limited native video/image) |
| **Chinese Video Models (Seedance 2.0, Wan 3.0, MiniMax H3)** | **Native official/aggregated channels, no CN KYC** | Partial / delayed availability | Community / open-weight only | Not supported |
| **API Protocol** | OpenAI-compatible, Anthropic, Gemini, `-async` | Custom REST / SDK | Custom Prediction REST / SDK | OpenAI-compatible |
| **429 Auto-Failover & Group Fallback** | Built-in multi-channel failover (`svip → vip → default`) | Platform-managed | Cold-start & queue dependent | Multi-provider routing |
| **Billing & UI Language** | RMB (`¥`) billing; Chinese-first dashboard | USD (`$`); English UI | USD (`$`); English UI | USD (`$`); English UI |
| **Known Trade-offs** | Dashboard is currently Chinese-only; does not list Sora, Runway, or Midjourney | Higher unit cost on bulk commercial runs | Per-second GPU billing can spike on cold starts | Focused on text/vision LLMs, not video batching |

---

## 4. Real-World Unit Cost Calculator Examples

- **10,000 E-Commerce Product Images** using `gpt-image-2.6-async`:  
  `10,000 × $0.0021 ≈ $21.00 total` (vs. $200–$400 on standard per-image APIs).
- **100 Faceless Short-Form Videos (10s each, 720p)** using `seedance-2.0-mini`:  
  `100 × 10s × $0.0125/s ≈ $12.50 total`.
- **1,000 4K Reference-Guided Brand Visuals** using `gemini-3.1-flash-image-preview-async`:  
  `1,000 × $0.0108 ≈ $10.80 total`.

---

## 5. Regenerating Tables with Live FX Rates

```bash
python3 scripts/generate_table.py --rate 7.25
```

## Contributing

Pull requests with verified latency benchmarks, updated provider pricing, or new multimodal model entries are welcome. Please edit `data/models.json` and run `scripts/generate_table.py` to keep tables consistent.
