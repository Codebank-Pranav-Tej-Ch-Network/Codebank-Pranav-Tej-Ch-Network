# Ch Venkata Sai Pranav Tej

**B.Tech CSE '28, IIT Tirupati (CGPA 9.04) · Systems, Efficient AI/ML & RL · Hyderabad, India**

<p>
  <a href="https://personal-website.chpranavtej.workers.dev"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/portfolio-banner-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/badges/portfolio-banner-light.svg" /><img src="./assets/badges/portfolio-banner-light.svg" width="560" alt="Personal Website and Portfolio" /></picture></a>
</p>

<p>
  <a href="https://www.linkedin.com/in/ch-venkata-sai-pranav-tej/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/linkedin-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/badges/linkedin-light.svg" /><img src="./assets/badges/linkedin-light.svg" height="28" alt="LinkedIn" /></picture></a>&nbsp;
  <a href="https://x.com/ChVSPranavTej"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/x-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/badges/x-light.svg" /><img src="./assets/badges/x-light.svg" height="28" alt="X: @ChVSPranavTej" /></picture></a>&nbsp;
  <a href="mailto:cs24b057@iittp.ac.in"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/email-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/badges/email-light.svg" /><img src="./assets/badges/email-light.svg" height="28" alt="Email: cs24b057@iittp.ac.in" /></picture></a>
</p>

<img src="./assets/kirito.gif" width="165" align="left" alt="Kirito waving hi" />

Hey, I'm **Pranav**, a CS undergrad at IIT Tirupati working at the overlap of **efficient AI/ML, reinforcement learning, and low-level systems**. I like building things that hold up under real hardware ceilings: quantized distillation, federated edge training, RL post-training, and bare-metal OS and architecture code. If it fits in memory without OOMing and passes its benchmarks honestly, I'm happy.

<br clear="left" />

### Research & Roles

- **Ex-Research Intern @ VIGIL, IIT Hyderabad**: Federated Learning for radiology captioning under Prof. C. Krishna Mohan & Dr. K. Naveen Kumar ([Federated-VLMs-Edge-Devices](https://github.com/Codebank-Pranav-Tej-Ch-Network/Federated-VLMs-Edge-Devices-for-Image-Captioning)).
- **Undergraduate Researcher @ [RISHA Lab](https://github.com/RISHA-LAB-IITT), IIT Tirupati**: Green Software & Systems.
- **Club Head @ [Sigma Squad](https://github.com/Sigma-Squad)**: AI/ML Club, IIT Tirupati.

### Selected Work

<table>
  <tr>
    <th colspan="2" align="left">AI/ML &amp; RL</th>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Real-Time Hindi-English Streaming S2ST</strong><br />
      <sub><code>Sarvam AI, Inter IIT Tech Meet 15.0</code> | <code>Lead, Part B</code> | <code>Private</code></sub><br /><br />
      Built Hinglish text generation (11.4k tasks), 6-model/40-voice TTS, a 3-model MTL cascade (2.42 MetricX, 98.96% audit pass), and Bulbul v3 target synthesis (117.5k WAVs), and assisted in GRPO-R4 LoRA ablations on Hibiki-Zero-3B (8xA100) cutting team audio LAAL 4.11 s -> 3.36 s (+5.4% number recall, 0 silence hallucinations).
    </td>
    <td width="50%" valign="top">
      <strong>Offline Feature-Based VLM Distillation</strong><br />
      <sub><code>CS303P</code> | <code>Solo</code></sub><br /><br />
      Distilled Qwen2.5-VL-72B into a 4-bit NF4 Qwen2-VL-2B student (122x compression, 2.59 MB LoRA, 0.9352 mAP@0.50 on BDD100K, 100% offline).
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/Codebank-Pranav-Tej-Ch-Network/chest-xray-neumonia-detection-competition">Pediatric Chest X-Ray Pneumonia Detection</a></strong><br />
      <sub><code>EE506L</code> | <code>Solo, 1st Place</code></sub><br /><br />
      0.99640 Public / 0.99029 Private LB trained strictly from scratch using a 320x320 CNN ensemble + radiographic stacker.
    </td>
    <td width="50%" valign="top">
      <strong>Soft Actor-Critic (SAC) &amp; Ablations</strong><br />
      <sub><code>CS533L</code> | <code>Solo</code></sub><br /><br />
      From-scratch PyTorch implementation (-128.7 +/- 0.5 across 50 fixed starts; analytic gradient verified to 6 decimals).
    </td>
  </tr>
  <tr>
    <th colspan="2" align="left">Systems &amp; OS</th>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>xv6 Lightweight Hypervisor, GPU MMIO Passthrough &amp; SMP Sync</strong><br />
      <sub><code>CS309L</code> | <code>Solo</code> · <a href="https://github.com/Codebank-Pranav-Tej-Ch-Network/xv6-vmm-gpu-mmio-passthrough">vmm-gpu</a> · <a href="https://github.com/Codebank-Pranav-Tej-Ch-Network/xv6-kernel-sync-deadlock-seqlock">kernel-sync</a></sub><br /><br />
      Ring-3 GPU BAR passthrough (<code>0x02000000</code>), trap-and-emulate VMM, 64B-aligned semaphores, 3-policy WFG deadlock engine, and <code>mfence</code> seqlocks.
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/Codebank-Pranav-Tej-Ch-Network/_BLANK_CS209P-RISCV-Simulator">Cycle-Accurate RISC-V RV32I Simulator</a></strong><br />
      <sub><code>CS209L/M</code> | <code>Co-Author</code></sub><br /><br />
      C++17 5-stage pipeline, split-L1/unified-L2 caches, 2-level page table + DTLB shootdown benchmarked over 1.3M+ accesses.
    </td>
  </tr>
</table>

### Core Stack

**Languages:** ![Python](https://img.shields.io/badge/Python-18181B?style=flat-square&logo=python&logoColor=3776AB) ![C/C++](https://img.shields.io/badge/C%2FC%2B%2B-18181B?style=flat-square&logo=cplusplus&logoColor=00599C) ![TypeScript](https://img.shields.io/badge/TypeScript-18181B?style=flat-square&logo=typescript&logoColor=3178C6)

**ML & RL:** ![PyTorch](https://img.shields.io/badge/PyTorch-18181B?style=flat-square&logo=pytorch&logoColor=EE4C2C) ![HuggingFace](https://img.shields.io/badge/HuggingFace-18181B?style=flat-square&logo=huggingface&logoColor=FFD21E) ![CUDA](https://img.shields.io/badge/CUDA-18181B?style=flat-square&logo=nvidia&logoColor=76B900)

**Systems & Infra:** ![Linux](https://img.shields.io/badge/Linux-18181B?style=flat-square&logo=linux&logoColor=FCC624) ![Docker](https://img.shields.io/badge/Docker-18181B?style=flat-square&logo=docker&logoColor=2496ED) ![Git](https://img.shields.io/badge/Git-18181B?style=flat-square&logo=git&logoColor=F05032) ![FastAPI](https://img.shields.io/badge/FastAPI-18181B?style=flat-square&logo=fastapi&logoColor=009688) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18181B?style=flat-square&logo=postgresql&logoColor=4169E1) ![SLURM](https://img.shields.io/badge/SLURM-18181B?style=flat-square&labelColor=18181B&color=A855F7)

### Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Codebank-Pranav-Tej-Ch-Network/Codebank-Pranav-Tej-Ch-Network/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Codebank-Pranav-Tej-Ch-Network/Codebank-Pranav-Tej-Ch-Network/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub contribution snake" src="https://raw.githubusercontent.com/Codebank-Pranav-Tej-Ch-Network/Codebank-Pranav-Tej-Ch-Network/output/github-contribution-grid-snake.svg" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
    <img alt="GitHub activity summary" src="./assets/stats-light.svg" width="720" />
  </picture>
</p>

<details>
  <summary><strong>Off the Clock (Anime, VNs &amp; Music)</strong></summary>
  <br />
  <table>
    <tr>
      <td valign="middle">
        <p>
          I have 10+ years of Indian Classical Carnatic Vocal &amp; Violin. When I step away from segfaults, loss curves, and the occasional CTF with <a href="https://ctftime.org/team/177031">Digital Wizards</a>, I'm usually unwinding with an anime, manga, or a long LN, WN or VN. I play gacha games occasionally.
        </p>
        <p>
          <a href="https://myanimelist.net/profile/AkaTsuki-Kazuki"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/mal-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/badges/mal-light.svg" /><img src="./assets/badges/mal-light.svg" height="28" alt="MyAnimeList: AkaTsuki-Kazuki" /></picture></a>
        </p>
      </td>
      <td align="center" valign="middle" width="210">
        <img src="./assets/aokana.gif" width="180" alt="Misaki vibing" /><br />
        <sub>when the loss & eval curves finally behave</sub>
      </td>
    </tr>
  </table>
</details>
