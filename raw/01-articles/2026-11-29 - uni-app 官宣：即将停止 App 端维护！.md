---
source_url: "https://mp.weixin.qq.com/s/qtmG3GVUoCX68jafN2kViw"
title: "uni-app 官宣：即将停止 App 端维护！"
account: "我是程序汪"
published_at: "2026-11-29 15:20:49"
saved_at: "2026-11-30 07:33:39"
sync_id: "art_cf9ab959f0704733a8f2ade057161773"
parse_status: "ok"
---

# uni-app 官宣：即将停止 App 端维护！

大家好，我是程序汪。

> DCloud 在 uni-app x 官方文档里更新了老 uni-app 的维护计划：2024 年已停止 nvue 和 5+ 的维护，2027 年初将停止 uni-app App 平台和 uni-app x VDOM 平台的维护。消息在问答社区已经有不少开发者在讨论。

今天程序汪把官方说法和实际影响整理一下。

![](assets/2026-11-29%20-%20uni-app%20%E5%AE%98%E5%AE%A3%EF%BC%9A%E5%8D%B3%E5%B0%86%E5%81%9C%E6%AD%A2%20App%20%E7%AB%AF%E7%BB%B4%E6%8A%A4%EF%BC%81/06650f64a06bee4cdd1ff1e7532607f6_MD5.png)

## 目录

- 一、官宣的具体内容
- 二、停止维护是什么意思
- 三、现有项目怎么选
- 四、迁移代码长什么样
- 五、AI 对 uni-app 这类框架的冲击

## 一、官宣的具体内容

官方文档“老 uni-app 还维护吗？”一节给出的时间线：

| 平台 | 状态 | 时间 |
| --- | --- | --- |
| uni-app nvue、5+ | 已停止维护 | 2024 年 |
| uni-app App 平台 | 将停止维护 | 2027 年初 |
| uni-app x VDOM 平台 | 将停止维护 | 2027 年初 |

原因是 uni-app x 在 2026 年推出蒸汽模式，原生渲染，并且兼容 js/ts 写法，官方认为老 uni-app App 平台继续维护的意义不大。

![](assets/2026-11-29%20-%20uni-app%20%E5%AE%98%E5%AE%A3%EF%BC%9A%E5%8D%B3%E5%B0%86%E5%81%9C%E6%AD%A2%20App%20%E7%AB%AF%E7%BB%B4%E6%8A%A4%EF%BC%81/3d2cdc0cc345608cd6ddff4dc392d13d_MD5.png)

HBuilderX 开发界面

## 二、停止维护是什么意思

官方原文说明，不再维护不是下线，而是没有重大问题（比如新手机系统不兼容）就不会再更新。已有的 HBuilderX 版本、云打包和项目代码都可以继续使用，应用不会突然无法运行。

实际风险在于系统适配：iOS 和 Android 每年大版本更新，停止维护后如果新系统出现兼容性问题，不会再有官方补丁，问题只能靠自己改源码或离线 SDK 解决。

## 三、现有项目怎么选

按开发目标分两种情况：

- 只做小程序 ：基本不受影响，uni-app 和 uni-app x 都可以继续用，小程序平台不在这次停止维护的范围内
- 做 App ：新项目直接用 uni-app x，老项目建议在 2027 年前安排迁移，尤其是需要长期上架维护的应用

uni-app x 蒸汽模式覆盖 iOS、Android、鸿蒙、Web 和小程序，隐私合规方面的接口也比老版本完善。

![](assets/2026-11-29%20-%20uni-app%20%E5%AE%98%E5%AE%A3%EF%BC%9A%E5%8D%B3%E5%B0%86%E5%81%9C%E6%AD%A2%20App%20%E7%AB%AF%E7%BB%B4%E6%8A%A4%EF%BC%81/8e82e0a695efef70c71c293b02f45fe4_MD5.png)

蒸汽模式介绍文档

## 四、迁移代码长什么样

蒸汽模式兼容 js/ts，页面结构和模板语法不变，主要变化是脚本写法。老 uni-app 选项式页面：

```
<script>
export default {
  data() {
    return { title: 'Hello' }
  },
  methods: {
    load() {
      uni.request({
        url: '/api/detail',
        success: (res) => { this.title = res.data.title }
      })
    }
  }
}
</script>
```

迁移到 uni-app x 组合式写法：

```
<script setup lang="ts">
import { ref } from 'vue'

// 响应式数据，模板中直接使用 title
const title = ref('Hello')

// 事件方法：请求成功后更新数据
const load = () => {
  uni.request({
    url: '/api/detail',
    success: (res) => {
      title.value = (res.data as any).title
    }
  })
}
</script>
```

模板部分和 pages.json 配置基本不用改，按官方升级指南逐页调整脚本即可。

![](assets/2026-11-29%20-%20uni-app%20%E5%AE%98%E5%AE%A3%EF%BC%9A%E5%8D%B3%E5%B0%86%E5%81%9C%E6%AD%A2%20App%20%E7%AB%AF%E7%BB%B4%E6%8A%A4%EF%BC%81/f7e8a547befeb264737a4447d3af0a74_MD5.png)

迁移前后代码对照

## 五、AI 对 uni-app 这类框架的冲击

跨端框架的核心卖点是少写一套代码，节省人力是选型时的主要理由。AI 编程正在削弱这个理由：让 AI 分别生成 Swift 和 Kotlin 两端代码，成本比几年前低很多，同一个页面写两遍不再需要两个完整的原生团队。

已经有实际案例。Shopify 今年 9 月宣布移动端回归原生，用 AI 辅助在 12 周内用 Swift 和 Kotlin 重建了 Shop 应用，Coinbase 也在推进类似的重写。微软 11 月的对比实验结论是，AI 让第二端界面的构建成本明显下降，但真机测试、应用商店审核和长期维护仍然需要人负责。

对 uni-app 来说要分两面看。小程序是封闭生态，AI 替代不了平台本身，这部分需求稳定；App 端面对的竞争更直接，官方把资源集中到 uni-app x 蒸汽模式、强调性能和原生体验，和这个背景有直接关系。中小团队用一套代码覆盖多端仍然划算，但跨端框架“省人”的理由，确实没有以前那么硬了。

---
原文链接：https://mp.weixin.qq.com/s/qtmG3GVUoCX68jafN2kViw
