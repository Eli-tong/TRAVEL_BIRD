# 玩家为什么还会回来？

2026-12-13 · [W3 校园证据](README.md) · [原创新论证](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/Semester1_Final_Archive/HuangHaoyang_Market_Pitch/Problem_RuleBreak_Innovation_Final.md) · Demo 代码快照 2f44f2f

**设计假设**　一次简短照料后，玩家可以离开，让小鸟自己旅行。若归来时的故事能让玩家想起自己的照料选择，下一次打开游戏可能来自好奇和牵挂。团队要检验的是减少持续在线要求后，这种动机是否存在。离线等待本身已有同类做法，动画、奖励和新鲜感也可能解释回访。

## 当前版本可以证明什么

| 可抽查证据 | 允许的表述 | 尚不能支持的推论 |
|---|---|---|
| [首旅走查](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/Semester1_Final_Archive/HuangHaoyang_Market_Pitch/Supporting/W2_First_Journey_Check.md) 与 [时间结算](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/game.ts#L403-L432) | 备餐、出发、离开再打开后，可按时间结算旅行并操作领卡。 | 计划内复开不能证明自发回访，耗时短也不能直接证明主观压力小。 |
| [食物与旅程事件](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/game.ts#L278-L347) 和 [相册正文选择](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/ui/PostcardViewer.tsx#L21-L29) | 旅程事件会参考食物、目的地。相册阅读器按卡片 ID 选正文。 | 更换便当必然改变同一张卡的回信内容，现有证据不支持。 |
| [初始食谱和库存](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/game.ts#L82-L102) 和 [首旅行囊奖励](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/config.ts#L274-L284) | 初始成品食物为零，仅解锁一种食谱，后续行囊奖励会解锁新食谱。 | 不能声称新玩家第一趟可任选两份便当，或平台已取消所有奖励。 |
| [历史反馈边界](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/Semester1_Final_Archive/HuangHaoyang_Market_Pitch/Evidence_Index.md) | 五份反馈可描述操作体验。另有一则转述提及想起便当后回来读信。 | 转述与五人是否重合、是否受提示均待核。不能以 1/5 或 1/6 报告回访率。 |

**关键时间顺序**　首次读到的正文发生在打开之后。它无法解释同一次打开。第一次回来可能受期待影响，读到的内容是否有意义，应该观察下一次行为。

## 一轮不要求改代码的观察

1. **出发后**　记录玩家是否自行离开、有无追问必须在线或错过会损失什么。结束时可问“刚才哪一步让你觉得必须继续玩？”允许回答没有。避免事先暗示回访目的。
2. **首次复开**　区分已有约定、提醒后复开、现场指导复开、无提示自述和有时间记录的无提示复开。仅最后一种可支持较强的行为描述。记录了离开但无法确认复开机会时标未知。
3. **读卡之后**　单列首次实际读到卡片且能观察满 72 小时的人。观察读后 24–72 小时是否再次独立打开，排除同一会话刷新，另记 24 小时以内行为。观察期内不发送回访暗示。回忆访谈放在观察窗后，先问“上次结束后发生了什么？”再问“你记得哪一部分？”
4. **报告反例**　只为领奖或收集而回来、记不住故事、觉得等待有压力、只在提醒后重开，都单列。若读信者多数只提奖励，结论收窄到“离线旅程与收集流程可运行”。小样本报人数、理由与未知数，不能声称故事提升了留存。

首卡入册、首次阅读和下一次复开是三个不同事件。当前未核实存在可自动追踪这些事件的分析系统。仅有自述时单列自述，无法观察时保留未知。使用同意参与的匿名记录，公开材料不放原始身份、联系方式或私人截图。

## 可选方向

“两份便当、两封回信”保持为候选设计。若继续探索，可用带 Concept 标注的故事板，或在已解锁便当后的后续旅程测试。固定卡面、目的地、等待时长和奖励，比较是否提及照料选择的两版来信。先检验玩家能否感知关联，再研究后续复开。故事板只能回答理解和偏好，真实行为仍需另行观察。本轮不承诺功能排期。

## 已执行的机制核验

2026-12-13 在隔离目录按 [GitHub 基准版本](https://github.com/Eli-tong/TRAVEL_BIRD/tree/2f44f2f6db95546eb3a15bffc37298a556f75544/)提取源码，逐文件比对 Git 对象哈希。Node.js 24.24.0，Vitest 3.2.6，Vite 7.1.5。只测所列逻辑，未执行完整前端或在线用户实验。复核日期与测试的模拟时间分开。

| 检查 | 结果 | 对证据的影响 |
|---|---|---|
| [首旅](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/firstTrip.test.ts) 20 项、[食物与卡片](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/foodPostcard.test.ts) 10 项、[核心逻辑](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/game.test.ts) 36 项、[独立领奖](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/travelRewardChannels.test.ts) 7 项 | 原项目 73 项通过，0 失败 | 能复核程序状态转换。测试由脚本控制时间和操作，不能算作 73 次试玩。 |
| 新增一项对照的前半段 | 初始只有一张已解锁的食谱，成品食物为 0。返程后相册为 0，先收行囊仍为 0，领明信片后为 1。 | 入册应以[写入相册](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/game.ts#L487-L510)为准。行囊、返程和读完正文均须分列。 |
| 同一对照的后半段 | 第二趟固定存档、目的地、时间、随机输入。两种便当对应不同事件，旅程故事字段不同。两次均抽到 wind_field_01，按阅读器使用的函数取到相同中文正文。 | 现版可以展示食物影响旅程事件。要主张同卡不同信，需要新增或验证另一条正文生成路径。 |

**可复核的差异**　两次事件标识分别为 `strawberry-cloud-bun_wind_field` 和 `carrot-crescent-crisp_wind_field`。[旅程生成逻辑](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/domain/game.ts#L319-L333)在首趟固定教学卡，之后按目的地抽卡。[普通卡正文函数](https://github.com/Eli-tong/TRAVEL_BIRD/blob/2f44f2f6db95546eb3a15bffc37298a556f75544/src/i18n/content.ts#L62)按卡片选文案。测试直接调用该函数，未做浏览器像素对比。该例说明“不同便当一定有不同信”不成立，不能推论所有旅程的故事都相同。

<details>
<summary>复现这项对照的 Vitest 代码</summary>

在基准版本的临时副本中把下面代码保存为 `src/domain/w3-proof.test.ts`，安装项目测试依赖后运行 `npx vitest run src/domain/w3-proof.test.ts`。测试在已解锁后人为给两个分支准备同样库存，隔离便当变量。没有改动团队游戏源文件或玩家存档。

```ts
import { expect, test } from "vitest"
import {
  createNewGame, startCooking, claimCooking, startTravel, setBagDestination,
  setBagFood, settleTravel, claimTravel, claimTravelPostcard, claimTravelSeeds
} from "./game"
import { postcardStory } from "../i18n/content"
import { translate } from "../i18n/dictionary"

test("W3 | same second trip, different lunch", () => {
  const t = Date.UTC(2026, 8, 13, 10)
  const bun = "strawberry-cloud-bun", crisp = "carrot-crescent-crisp"
  let game = createNewGame(t)
  expect(game.unlocked.recipes).toEqual([bun])
  expect(game.inventory.foods[bun]).toBe(0)
  game = claimCooking(startCooking(game, bun, t), t + 3000)
  game = setBagDestination(game, "wind_field", t + 3000)
  game = startTravel(setBagFood(game, bun, t + 3000), t + 4000, () => 0)
  const back = game.currentJourney!.returnsAt
  const returned = settleTravel(game, back)
  const seedsOnly = claimTravelSeeds(structuredClone(returned), back)
  expect(returned.album.collected).toHaveLength(0)
  expect(seedsOnly.album.collected).toHaveLength(0)
  expect(claimTravelPostcard(seedsOnly, back).album.collected).toHaveLength(1)
  const base = claimTravel(returned, back)
  expect(base.unlocked.recipes).toContain(crisp)
  // Test fixture only. Give both branches identical inventories.
  base.inventory.foods[bun] = base.inventory.foods[crisp] = 1
  function run(food: typeof bun | typeof crisp) {
    let g = setBagDestination(structuredClone(base), "wind_field", back + 1000)
    g = setBagFood(g, food, back + 1000)
    const j = startTravel(g, back + 2000, () => 0).currentJourney!
    expect(j.postcardId).toBe("wind_field_01")
    const copy = postcardStory((key, args) => translate("zh-CN", key, args), j.postcardId)
    expect(copy.length).toBeGreaterThan(0)
    return { event: j.eventId, story: j.story, copy }
  }
  const a = run(bun), b = run(crisp)
  expect(a.event).not.toBe(b.event)
  expect(a.story).not.toBe(b.story)
  expect(a.copy).toBe(b.copy)
  console.log(a.event, b.event, a.copy === b.copy)
})
```

</details>
