# buy-me-a-car

<!-- generated:languages -->
[English](README.md) | **简体中文**
<!-- /generated:languages -->

让 agent 帮你在美国买车，从定需求一路办到提车：整理需求、搜库存、把各家落地价（OTD）算到同一口径上比较、回复经销商、审文件，最后核对提车当天的事项。

<!-- generated:badges -->
[![Claude Code: Skill](https://img.shields.io/badge/Claude%20Code-Skill-D97757)](https://docs.claude.com/en/docs/claude-code/skills)
[![Version: v1.2.0](https://img.shields.io/badge/Version-v1.2.0-blue)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Config Schema: v1](https://img.shields.io/badge/Config%20Schema-v1-informational)](CONFIG.md)
[![Built with: skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet)](https://github.com/DaizeDong/skill-smith)
<!-- /generated:badges -->

## 这是什么

这是一个 agent skill 包。[orchestrator](skills/orchestrator/SKILL.md)（`buy-me-a-car`）负责跑完整个购车流程。第一轮调研做完就交付一份私有的对比表和买家调研 HTML/PDF，不用等经销商给出书面报价。[skills/](skills/) 下还有十五个小助手，每个只管一件事：算 OTD、查各州税费、看 CARFAX 报告、核 CPO 资格、比较租车和全款、估置换车价、选付款方式、比保险、约车检、起草给经销商的回复、整理收件箱、生成档案、核对提车当天的事项。触发条件写在各自的 SKILL.md 里。它为什么这样做（按总成本比较、私下的预算上限、证据可追溯、对外动作先经授权）写在 [PHILOSOPHY_CN.md](PHILOSOPHY_CN.md)。

<p align="center">
  <a href="docs/diagrams/workflow-en.png"><img width="760" src="docs/diagrams/workflow-en.png" alt="购车流程：需求、市场调研与首份报告，可选的报价与车况核查，最后由买家决定成交、调整或暂停。"></a>
</p>

它不是经销商，也不是中介，更不提供实时价格。它不会自己装邮箱访问、后台定时任务或预约服务，宿主有什么就用什么。发消息、预约、付款这类动作，每一项都要买家授权。

## 安装

需要 Python 3.10+、Git、用来生成 PDF 的 Chromium 或 Edge，以及本机的
[fleet-guards](https://github.com/DaizeDong/fleet-guards) 和
[fleet-style](https://github.com/DaizeDong/fleet-style) 检出，路径分别由
`git config --global fleet.guards` 和 `fleet.style` 指定。

```sh
git clone https://github.com/DaizeDong/buy-me-a-car.git
cd buy-me-a-car
git config core.hooksPath .githooks
python -m pip install -r requirements.txt -e "$(git config --get fleet.guards)"
python tools/install.py            # 预览
python tools/install.py --apply    # 把 16 个 skill 链接到 ~/.agents/skills（其他宿主用 --target）
python tools/doctor.py
```

Claude 插件宿主也可以直接通过 `.claude-plugin/plugin.json` 加载这个仓库。装好后开一个新的 agent 会话。

## 私有存储

真实的购车条件、页面抓取、报价、收件箱状态、报告和反馈只放在一个私有（PRIVATE）的伴生 Git 仓库里，绝不进这个仓库。先用一个选择变量指向它，再确认写入位置：

```sh
export BUY_ME_A_CAR_CONFIG="<private-companion-root>"   # 或 BUY_ME_A_CAR_DATA_DIR=<companion>/data
python tools/runtime_paths.py --write
```

新伴生仓先初始化一次：
`python skills/orchestrator/scripts/config_cli.py init --config-dir "<private-companion-root>"`。
写入必须落在 `<companion>/data` 里面；没有伴生仓时，读取会报 `UNINITIALIZED`。设置项（PDF 用的浏览器和超时）都有默认值，见 [CONFIG.md](CONFIG.md)。初始化、选择变量的优先顺序、切换伴生仓和保留策略见 [DATA.md](DATA.md)，伴生仓的目录结构见 [storage.contract.json](storage.contract.json)。

## 示例

一个虚构的马里兰州经销商算例，费用都是演示用的：

```sh
python skills/orchestrator/scripts/otd_calculator.py --state MD --sales 30000 --doc 800 --title 200 --reg 120.50 --forward --json
```

[examples/](examples/README.md) 里有九个生成出来的虚构场景，用来说明预期行为，不代表实测效果。

## 局限

- 州数据覆盖 50 个州和 DC，但经过核实的计算配置要少得多，依据过时后配置也随之失效；不知道的字段就标为未知。
- 库存、优惠、CPO 条款和各项费用都在用到时按来源核实；抓下来的车源只说明当时看到了什么，不代表现在还有车。
- 买家调研报告只出中文；给经销商的方案有英文、中文、西班牙文三种版式；经销商邮件只出 ASCII 英文。
- 邮件、日程、送达和预约都依赖宿主的集成，也都要经过授权。

## 文档

<!-- generated:docs -->
- [CONFIG.md](CONFIG.md)（英文）
- [DATA.md](DATA.md)（英文）
- [PHILOSOPHY_CN.md](PHILOSOPHY_CN.md)
- [ROADMAP.md](ROADMAP.md)（英文）
<!-- /generated:docs -->

## 致谢与引用

本仓库用 [skill-smith](https://github.com/DaizeDong/skill-smith)（MIT）构建，buy-me-a-car 使用自己的 [LICENSE](LICENSE)。引用 buy-me-a-car 请用 [CITATION.cff](CITATION.cff)（GitHub 上的 "Cite this repository"）。

## 许可

MIT 许可，见 [LICENSE](LICENSE)。
