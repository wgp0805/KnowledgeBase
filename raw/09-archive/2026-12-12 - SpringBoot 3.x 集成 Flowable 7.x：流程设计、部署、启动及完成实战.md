---
source_url: "https://mp.weixin.qq.com/s/n-5t9g8iHMfgtIMaqWKYQQ"
title: "SpringBoot 3.x 集成 Flowable 7.x：流程设计、部署、启动及完成实战"
account: "Java学习者社区"
published_at: "2026-12-12 20:27:27"
saved_at: "2026-12-12 22:17:47"
sync_id: "art_e3f33aa21a2a4a39b9682f198d05aafa"
parse_status: "ok"
---

# SpringBoot 3.x 集成 Flowable 7.x：流程设计、部署、启动及完成实战

将 **Java学习者社区**** **设为“**星标****⭐**”

第一时间收到文章更新

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/47d76a8f9bf8977d8b2f77bcbf8b7699_MD5.png)

来源：blog.csdn.net/weixin_56672359

**在线 Java 面试刷题（已更新362题，25个分类，图文并茂）**：https://www.quanxiaoha.com/java-interview

**目录**

- 一、Flowable 简介
- 二、Spring Boot3 整合
- 三、流程定义
- 四、部署流程
- 五、查询部署的全部流程
- 六、发起审批
- 七、查询所有发起的流程及展示状态
- 八、我的代办任务
- 九、完成任务
- 十、驳回任务
- 十一、 完成效果展示

## 一、Flowable 简介

Flowable 是一个轻量级、开源的业务流程管理（BPM）和工作流引擎，旨在帮助开发者和企业实现业务流程的自动化。它支持 BPMN 2.0 标准，适用于各种规模的企业和项目。Flowable 的核心功能包括流程定义、流程执行、任务管理、历史记录查询等，广泛应用于企业级应用中。

官网：https://www.flowable.com/open-source/docs/

## 二、Spring Boot3 整合

环境：JDK21、Spring Boot3.4.1、Flowable7.1.0

#### 1. 引入依赖

```
<!-- Flowable启动引擎 -->
<dependency>
    <groupId>org.flowable</groupId>
    <artifactId>flowable-spring-boot-starter</artifactId>
    <version>7.1.0</version>
</dependency>
```

#### 2. yml 配置

注意本文数据源、数据库是 MySQL 和 Druid，各位码友请根据实际情况调整

```
spring:
  #配置数据源
  datasource:
    #MySQL
    driver-class-name: com.mysql.cj.jdbc.Driver
    url: jdbc:mysql://127.0.0.1:3306/foleable?useUnicode=true&characterEncoding=utf-8&serverTimezone=UTC&useSSL=false&allowPublicKeyRetrieval=true
    username: root
    password: 123456
    type: com.alibaba.druid.pool.DruidDataSource

flowable:
  # 开启定时任务JOB
  async-executor-activate: true
  # 在引擎启动时，会自动更新数据库架构
  database-schema-update: true
```

#### 3. 线程池配置

- 提供一个全局的默认线程池
- 提供一个 folwable 依赖的线程池，注意 Bean 的名称一定要是  `applicationTaskExecutor`

```
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.scheduling.concurrent.ThreadPoolTaskExecutor;

import java.util.concurrent.ThreadPoolExecutor;

/**
 * 统一线程池管理
 *
 * @author xie
 **/
@Configuration
public class ThreadPoolTaskConfig {

    @Bean("applicationTaskExecutor")
    public ThreadPoolTaskExecutor applicationTaskExecutor() {
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        //此方法返回可用处理器的虚拟机的最大数量; 不小于1
        int core = Runtime.getRuntime().availableProcessors();
        executor.setCorePoolSize(core);//设置核心线程数
        executor.setMaxPoolSize(core * 2 + 1);//设置最大线程数
        executor.setKeepAliveSeconds(120);//除核心线程外的线程存活时间
        executor.setQueueCapacity(120);//如果传入值大于0，底层队列使用的是LinkedBlockingQueue,否则默认使用SynchronousQueue
        executor.setThreadNamePrefix("thread-default-execute");//线程名称前缀
        executor.setRejectedExecutionHandler(new ThreadPoolExecutor.AbortPolicy());//设置拒绝策略，抛出 RejectedExecutionException来拒绝新任务的处理。
//        executor.setRejectedExecutionHandler(new ThreadPoolExecutor.CallerRunsPolicy());//设置拒绝策略，使用主线程
//        executor.setRejectedExecutionHandler(new ThreadPoolExecutor.DiscardPolicy());//设置拒绝策略，直接丢弃掉
//        executor.setRejectedExecutionHandler(new ThreadPoolExecutor.DiscardOldestPolicy());//设置拒绝策略，丢弃最早的未处理的任务请求。
        return executor;
    }
}
```

不配置线程池可能出现以下错误

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/975516d3cd61825821219af36791a0c1_MD5.png)

不配置线程池可能出现的错误

## 三、流程定义

- 官方流程设计器

```
docker run -p 9096:8080 -d --name flow flowable/flowable-ui:6.8.0
```

- 访问 IP 加启动容器的端口

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/f2a416f861cb411ab66e2b431fbd8611_MD5.png)

Flowable UI 登录页面默认账户/密码：admin/test

- 进入设计器

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/e7e1210b8cfd4075c446cb307f9799ba_MD5.png)

进入设计器
- 创建流程并设计

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/60a2fbddb7e5b0b7fea55ecd7a8d1ada_MD5.png)

创建流程
- 创建测试流程

这里先简单画个流程，后期写个详细流程图的绘画

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/7175b24fa8b5c54270c0b5d5d3114712_MD5.png)

创建测试流程
- 确定后进入设计界面

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/850406ac322c20b9d1f46e453683c5c6_MD5.png)

流程设计界面
- 添加用活动后设置名称

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/aced9f9a471243e0fbc088581f681e39_MD5.png)

添加活动并设置名称
- 点击用户任务设置用户任务的执行人

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/877a01af4385f20e41677e419554ba62_MD5.png)

设置用户任务执行人
- 这里先简单设置一个固定的人，分配用户 ID 为：user1

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/a10d096bbfa35f0121b3c3eecf9f13af_MD5.png)

分配用户 user1
- 再重复添加一个用户任务，添加一下结束事件

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/53302dd5bc17cd4ea64706f6f35f9059_MD5.png)

添加用户任务和结束事件
- 最后就依次连线就行了，选中开始节点然后连接到用户

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/59a8ede11a4e3e96986e82643aa10192_MD5.png)

选中开始节点连接到用户任务

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/9a8e996145233525d096f2f79719e913_MD5.png)

流程连线最后的效果图

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/617a96a3e217194147a3240fb8000a2b_MD5.png)

流程最终效果图点击保存

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/a388cbacbe6b9bb58fe5af2e2e81fc55_MD5.png)

保存流程

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/41211bba8a99e6d7ad9929b6aed52dfb_MD5.png)

保存流程选择查看刚刚创建的流程

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/c9fc3a2fc3b0f9c81b4d42d8ca9697a9_MD5.png)

查看已创建的流程导出 XML

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/9ce78b07e641ef5a3039913a27b48ba8_MD5.png)

导出 XML

## 四、部署流程

#### 1. 把导出的 xml 放入我们工程的 resources 目录

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/a4091362664dde2712afd3e2bcfe2f69_MD5.png)

xml 文件放入 resources 目录

#### 2. 部署流程(这里先把我们后面用到的查询服务都注入)

```
@Resource
private RepositoryService repositoryService;

@Resource
private RuntimeService runtimeService;

@Autowired
private TaskService taskService;

@Resource
private HistoryService historyService;

@Resource
IdentityService identityService;

/**
 * 初始化流程
 *
 * @method: initFlow
 * @return:
 * @author: xie
 * @date: 2024/12/24 上午9:26
 **/
@GetMapping("initFlow")
@Transactional(rollbackFor = Exception.class)
public void initFlow() {
    // 获取bpmn文件夹的所有.bpmn20.xml文件
    ClassPathResource bpmnFolder = new ClassPathResource("bpmn/");
    var files = bpmnFolder.getFile().listFiles((dir, name) -> name.endsWith(".bpmn20.xml"));

    if (files != null && files.length > 0) {
        // 创建部署对象
        var deploymentBuilder = repositoryService.createDeployment();

        for (var file : files) {
            // 添加BPMN文件到部署
            deploymentBuilder.addInputStream(file.getName(), file.toURI().toURL().openStream());
        }

        // 执行部署
        Deployment deployment = deploymentBuilder.deploy();
    }
}
```

## 五、查询部署的全部流程

当然这里也可以进行分页查询已经写在下面注释了，这里为了测试，我就简单写了

```
/**
 * 查询所有的流程实例
 *
 * @method: queryAllDeployedProcesses
 * @return:
 * @author: xie
 * @date: 2024/12/20 下午1:12
 **/
@GetMapping("/queryAllDeployedProcesses")
public List<JSONObject> queryAllDeployedProcesses() {
    List<JSONObject> jsonObjects = new ArrayList<>();

    // 查询所有流程定义
    List<ProcessDefinition> processDefinitions = repositoryService.createProcessDefinitionQuery()
            .orderByProcessDefinitionKey().asc() // 按流程定义的 Key 排序
            .latestVersion() // 只查询每个流程定义的最新版本
            .list();

    // 打印所有已部署的流程的 key 和 name
    for (ProcessDefinition processDefinition : processDefinitions) {
        System.out.println("Process ID: " + processDefinition.getId());
        System.out.println("Process Key: " + processDefinition.getKey());
        System.out.println("Process Name: " + processDefinition.getName());
        System.out.println("Process Version: " + processDefinition.getVersion());
        JSONObject object = new JSONObject();
        object.put("id", processDefinition.getId());
        object.put("key", processDefinition.getKey());
        object.put("name", processDefinition.getName());
        object.put("version", processDefinition.getVersion());

        jsonObjects.add(object);
    }

    //分页查询
    // 创建查询对象
    //        ProcessDefinitionQuery query = repositoryService.createProcessDefinitionQuery()
    //                .latestVersion() // 只查询最新版本的流程定义
    //                .orderByProcessDefinitionKey().asc(); // 按流程定义的 Key 升序排序
    //
    //        // 获取总条数
    //        long totalCount = query.count();
    //
    //        // 分页查询流程定义
    //        List<ProcessDefinition> processDefinitions = query.listPage((pageNum - 1) * pageSize, pageSize);

    return jsonObjects;
}
```

看看界面的效果吧，这个简单的前端页面展示方便查询

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/6a527742073b236230e21751af014d48_MD5.png)

流程查询页面效果

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/ce4399e54ce911c9d7645f2e30d24a30_MD5.png)

流程查询页面效果

## 六、发起审批

```
/**
 * 是否被拒绝标记
 */
public static final String REFUSEFLAG = "refuseFlag";

/**
 * 发起流程
 *
 * @param key : 流程信息
 * @method: startFlow
 * @return:
 * @author: xie
 * @date: 2024/12/20 下午1:43
 **/
@GetMapping("/startFlow")
@Transactional(rollbackFor = Exception.class)
public String startFlow(@RequestParam("key") String key) {
    Map<String, Object> map = Map.of(
            "businessType", "业务类型（业务审批、请假、出差等）",
            "day", 1,
            REFUSEFLAG, false
    );

    //发起人用户ID
    String userId = SysConstan.USER_ID;

    //订单号
    String businessKey = "PO00001";

    //参数一 流程key
    //参数二 页面单据类型（比如请假流水号、订单号等）
    //参数三 运行时变量信息比如请假天数
    //设置发起人
    identityService.setAuthenticatedUserId(userId);

    //启动流程变量
    ProcessInstance processInstanceByKey = runtimeService.startProcessInstanceByKey(key, businessKey, map);

    log.info("流程实例id-{}", processInstanceByKey.getId());

    // 清除当前用户
    identityService.setAuthenticatedUserId(null);
    return processInstanceByKey.getId();
}
```

**注意：**

**参数 key：** 指的是我们上一步部署流程后得到的 key 也就是页面查询的 key

map 对象是设置的变量集，比如我们请假的时候可能要根据不同的天数走不同的分支，这里的变量集后期可以自己封装一个对象指定一些必须传入的变量信息

**拒绝标记：** 由于 Flowable 并不会记录流程是否是被拒绝而结束的流程实例

**userId：** Flowable 默认是无状态的可以通过  `identityService`  临时设置发起人

**businessKey：** 业务订单号，可以把它看做是审批的单据号后面审批通过了需要通知业务系统的时候需要用到

## 七、查询所有发起的流程及展示状态

这里包含了：我的发起、我参与审批的流程、根据业务单号查询审批流程等查询功能

```
/**
 * 查询所有流程实例
 *
 * @method: queryAllprocess
 * @return:
 * @author: xie
 * @date: 2024/12/20 下午3:35
 **/
@GetMapping("queryAllprocess")
public List<JSONObject> queryAllprocess() {
    // 获取所有活跃的流程实例（包括已结束的）
    List<HistoricProcessInstance> allProcessInstances = historyService.createHistoricProcessInstanceQuery()
            //查询用户参与过的流程实例
            //.involvedUser("1")
            //查询发起人用户
            //.startedBy(SysConstan.USER_ID)
            //根据变量查询（自己设的变量）
            //.variableValueEquals("businessType", "查询的业务类型")
            //根据订单号模糊查询
            //.processInstanceBusinessKeyLikeIgnoreCase("orderCode")
            .orderByProcessInstanceStartTime().asc() // 可以按ID排序，便于调试
            .list(); // 查询所有的流程实例，包括历史的和活跃的

    List<JSONObject> jsonObjects = new ArrayList<>();

    for (HistoricProcessInstance processInstance : allProcessInstances) {
        String processInstanceId = processInstance.getId();
        JSONObject json = new JSONObject();
        if (processInstance.getEndTime() == null) {
            json.put("status", "审批中");
        } else {
            json.put("status", "审批完成");
        }
        json.put("id", processInstance.getProcessDefinitionId());
        json.put("processInstanceId", processInstanceId);
        json.put("startUser", processInstance.getStartUserId());
        json.put("key", processInstance.getProcessDefinitionKey());
        json.put("businessKey", processInstance.getBusinessKey());
        json.put("name", processInstance.getProcessDefinitionName());
        json.put("deleteReason", processInstance.getDeleteReason());
        json.put("startTime", DateUtil.format(processInstance.getStartTime(), "yyyy-MM-dd HH:mm:ss"));
        json.put("endTime", processInstance.getEndTime() != null ? DateUtil.format(processInstance.getEndTime(), "yyyy-MM-dd HH:mm:ss") : "");

        // 获取与任务相关的所有变量
        // 获取该流程实例的变量
        List<HistoricVariableInstance> variables = historyService.createHistoricVariableInstanceQuery()
                .processInstanceId(processInstanceId)
                .list();
        if (CollUtil.isNotEmpty(variables)) {
            for (HistoricVariableInstance variable : variables) {
                json.put(variable.getVariableName(), variable.getValue());

                if (REFUSEFLAG.equals(variable.getVariableName()) && variable.getValue() != null && variable.getValue().toString().equalsIgnoreCase("true")) {
                    json.put("status", "审批驳回");
                }
            }
        }

        jsonObjects.add(json);
    }

    return jsonObjects;
}
```

这里就用到了发起流程时是否驳回这个变量，判断当前业务单据是否被驳回

查询流程时可以有多种条件查询比如查询我发起的审批流程上面代码已经列出查询条件

对应的页面简单展示，发起后进入到用户一审批

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/44f3092ee9104a3ce8ae435492040537_MD5.png)

流程发起后进入用户一审批

## 八、我的代办任务

这里注释了用户 ID 条件查询，实际业务系统应该是要设置当前用户的 ID 查询

```
/**
 * 获取代办列表 (这里暂时查看所有的)
 *
 * @method: getTasks
 * @return:
 * @author: xie
 * @date: 2024/12/20 下午1:44
 **/
@GetMapping("/allTasks")
public List<JSONObject> getTasks() {
    List<Task> taskList = taskService
            .createTaskQuery()
            //查询业务类型为指定的任务
            //.processInstanceBusinessKey("LEAVE")
            //查询所有zhangsan用户代办的任务
            //.taskAssignee(SysConstan.USER_ID)
            .list();

    List<JSONObject> jsonObjects = new ArrayList<>();

    for (Task task : taskList) {
        JSONObject json = new JSONObject();
        json.put("id", task.getId());
        json.put("name", task.getName());
        json.put("user", task.getAssignee());
        json.put("processDefinitionId", task.getProcessDefinitionId());
        json.put("processInstanceId", task.getProcessInstanceId());

        // 获取与任务相关的所有变量
        Map<String, Object> taskVariables = taskService.getVariables(task.getId());

        // 打印出任务的变量
        json.putAll(taskVariables);

        jsonObjects.add(json);
    }

    return jsonObjects;
}
```

## 九、完成任务

这里的任务 ID 为上面我的代办任务接口查询出来 Task 的 ID

```
/**
 * 完成任务
 *
 * @method: testComplete
 * @return:
 * @author: xie
 * @date: 2024/12/20 下午1:44
 **/
@GetMapping("/testComplete")
@Transactional(rollbackFor = Exception.class)
public boolean testComplete(@RequestParam("id") String taskId) {     // 获取任务对应的流程实例ID
    Task task = taskService.createTaskQuery().taskId(taskId).singleResult();

    // 检查任务是否为空
    if (task == null) {
        System.out.println("任务不存在");
        return false;
    }

    String processInstanceId = task.getProcessInstanceId();

    String orderCode = (String) runtimeService.getVariable(processInstanceId, "orderCode");

    log.info("业务单据:{}", orderCode);
    // 1. 设置新执行者
    //taskService.setAssignee(taskId, newAssigneeId); // 任务的执行者被替换为新的用户

    taskService.addComment(taskId, processInstanceId, "备注信息test");
    // 完成任务
    taskService.complete(taskId);

    // 查询当前流程实例的所有活动任务
    boolean isFinish = processInstanceFinished(processInstanceId);
    log.debug("流程是否完成L：{}", isFinish);

    return isFinish;
}

/**
 * 校验当前流程是否结束了
 *
 * @method: isProcessInstanceFinished
 * @param processInstanceId :
 * @return:
 * @author: xie
 * @date: 2024/12/23 下午1:57
 **/
public boolean processInstanceFinished(String processInstanceId) {
    // 获取当前流程实例
    ProcessInstance processInstance = runtimeService.createProcessInstanceQuery()
            .processInstanceId(processInstanceId)
            .singleResult();

    // 如果 processInstance 为空，表示该流程实例已结束
    return processInstance == null;
}
```

## 十、驳回任务

 `processInstanceId`  指的是发起流程的实例 ID

```
/**
 * 驳回流程
 *
 * @method: stopFlow
 * @param processInstanceId :
 * @return:
 * @author: xie
 * @date: 2024/12/24 下午4:38
 **/
@GetMapping("stopFlow")
@Transactional(rollbackFor = Exception.class)
public void stopFlow(@RequestParam("id") String processInstanceId) {
    // 在删除前设置拒绝变量
    runtimeService.setVariable(processInstanceId, "refuseFlag", true);

    //拒绝 后一个参数是拒绝的原因
    runtimeService.deleteProcessInstance(processInstanceId, "驳回任务备注原因");
}
```

## 十一、 完成效果展示

#### 1. BPMN-JS 插件渲染的连接线不起效果

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/533e0497d76c32792edf6cabdea6e6f6_MD5.png)

BPMN-JS 插件渲染效果

#### 2. Flowable 引擎自带构建的图片没有经过的节点

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/7a8eeb3ebbb29adeb7d7f852af52399c_MD5.png)

Flowable 引擎生成的流程图

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/22b53653fc5f7f31a7165da3ffbaeb91_MD5.png)

Flowable 引擎生成的流程图

[加入小哈的星球](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)，你将获得: **专属的项目实战（4个项目） / 1v1 提问 / 简历修改 / Java 学习路线 / **社群讨论 / **学习打卡 / 每月赠书**

- 《仿小红书（微服务架构 ）》 已完结，基于 Spring Cloud Alibaba + Spring Boot 3.x + JDK 17..., [点击查看项目介绍](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247538491&idx=1&sn=576995017721766d0fe15723fd135619&chksm=fd5787bdca200eab54d2fb8ca07fcc2bffdec3eaab4ab82ab5eaf949f0254c1683455e02010b&token=343952052&lang=zh_CN&scene=21#wechat_redirect) ； 演示地址： http://116.62.199.48:7070/
- 《 Spring AI 应用（RAG 智能客服） 》已完结, 基于 Spring AI 2.x + Spring Boot 4.x + JDK 21
- 《 秒杀系统设计 》正在更新中，单体到微服务高并发架构演进

- 《 前后端分离博客项目（全栈开发） 》 已完结,演示链接： http://116.62.199.48/
- 项目阅读地址： https://quanxiaoha.com/column

截止目前，**累计输出 150w+ 字，讲解图 4013+ 张，还在持续爆肝中..** [戳我加入学习，解锁全部项目，已有4900+小伙伴加入](https://mp.weixin.qq.com/s?__biz=MzU4MDUyMDQyNQ==&mid=2247566317&idx=1&sn=ede64496766addace122dd32f6cfbdcf&scene=21#wechat_redirect)

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/df95f03fcf108bf41e98f713f22df8c0_MD5.gif)

![](assets/2026-12-12%20-%20SpringBoot%203.x%20%E9%9B%86%E6%88%90%20Flowable%207.x%EF%BC%9A%E6%B5%81%E7%A8%8B%E8%AE%BE%E8%AE%A1%E3%80%81%E9%83%A8%E7%BD%B2%E3%80%81%E5%90%AF%E5%8A%A8%E5%8F%8A%E5%AE%8C%E6%88%90%E5%AE%9E%E6%88%98/f08b267459fe5c336a6eb80f550385c9_MD5.webp)

```
1. 我的私密学习小圈子，从0到1手撸企业实战项目~
2. 40 亿个 QQ 号，限制 1G 内存，如何去重？
3. 8 个让你直呼卧槽的 Docker 神器，让你的服务器瞬间开挂！
4. 阿里又开源一款数据同步工具，稳定又高效，好用到爆！
```

```

```

```
最近面试BAT，整理一份面试资料《Java面试BATJ通关手册》，覆盖了Java核心技术、JVM、Java并发、SSM、微服务、数据库、数据结构等等。
获取方式：点“在看”，关注公众号并回复 Java 领取，更多内容陆续奉上。
```

```
PS：因公众号平台更改了推送规则，如果不想错过内容，记得读完点一下“在看”，加个“星标”，这样每次新文章推送才会第一时间出现在你的订阅列表里。
点“在看”支持小哈呀，谢谢啦
```

---
原文链接：https://mp.weixin.qq.com/s/n-5t9g8iHMfgtIMaqWKYQQ
