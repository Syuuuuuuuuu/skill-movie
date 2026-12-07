# Gemini协同分析策略 - AI漫剧导演方法论提取

## 📋 项目目标
从《电影镜头设计：从构思到银幕》中提取专业知识，构建**AI漫剧导演方法论**，用于指导AI生成高质量分镜和转场。

---

## 🎯 核心问题
1. **10秒场景如何拆分多个分镜？**
2. **不同场景类型需要什么转场方式？**
3. **如何控制节奏（快/中/慢镜组合）？**
4. **什么情况用什么景别（特写/近景/中景/远景/全景）？**
5. **如何用镜头语言传达情绪？**

---

## 🔄 四阶段提示词策略

### 📍 **第一阶段：目录与结构识别**
**目标**: 识别书籍章节结构，定位关键知识区域

**输入**: 前30页图片（目录区域）

**Gemini提示词**:
```
你是一位专业的电影教材分析专家。我需要你分析《电影镜头设计》教材的目录结构。

**任务**:
1. 识别并提取完整目录（章节名称 + 页码）
2. 标注与以下主题相关的章节：
   - 分镜设计与拆分
   - 镜头类型（景别、角度、运动）
   - 转场技巧与应用场景
   - 节奏控制与时长设计
   - 情绪传达与视觉语言
   - 场景类型分析（对话/动作/情感）

3. 按重要性排序这些章节（1-5星）
4. 推荐优先阅读的章节顺序

**输出格式**:
```json
{
  "total_chapters": 数字,
  "toc": [
    {
      "chapter": "章节名称",
      "page_start": 起始页码,
      "page_end": 结束页码（如果能识别）,
      "topics": ["分镜设计", "转场技巧"],
      "priority": 5,
      "reason": "为什么重要"
    }
  ],
  "recommended_reading_order": [章节名称列表],
  "key_sections_for_ai_comic": {
    "storyboard_splitting": "对应章节",
    "transition_techniques": "对应章节",
    "rhythm_control": "对应章节",
    "shot_types": "对应章节",
    "emotion_conveyance": "对应章节"
  }
}
```
```

---

### 📍 **第二阶段：核心知识深度提取**
**目标**: 从关键章节中提取具体的方法论和技巧

**输入**: 根据第一阶段定位的关键章节页面图片（分批处理）

#### 2.1 分镜拆分知识提取

**Gemini提示词**:
```
你是一位AI漫剧导演专家。请分析这些页面中关于**分镜设计**的专业知识。

**分析重点**:
1. **分镜数量决策**
   - 不同时长场景（3秒/5秒/10秒/15秒）建议多少个分镜？
   - 不同场景类型（对话/动作/追逐/情感）的分镜密度？

2. **分镜拆分原则**
   - 何时需要多机位切换？
   - 如何通过分镜增强戏剧张力？
   - 哪些场景需要密集分镜（快节奏）？
   - 哪些场景需要长镜头（慢节奏）？

3. **分镜类型组合**
   - 建立镜头（Establishing Shot）
   - 正反打（Shot-Reverse-Shot）
   - 过肩镜头（Over-the-Shoulder）
   - 插入镜头（Insert Shot）
   - 反应镜头（Reaction Shot）

**输出格式**:
```json
{
  "storyboard_splitting_rules": [
    {
      "scene_type": "对话场景",
      "duration": "10秒",
      "recommended_shots": 4-6,
      "shot_sequence": ["建立镜头(2s)", "正打(2s)", "反打(2s)", "反应镜头特写(2s)", "过肩结束(2s)"],
      "reasoning": "为什么这样安排",
      "examples": "书中实例"
    }
  ],
  "shot_density_matrix": {
    "high_density": ["动作场景", "追逐场景"],
    "medium_density": ["对话场景", "日常场景"],
    "low_density": ["情感场景", "风景场景"]
  },
  "key_principles": ["原则1", "原则2"]
}
```
```

#### 2.2 转场技巧提取

**Gemini提示词**:
```
你是电影剪辑专家。请提取这些页面中关于**转场技巧**的知识。

**分析重点**:
1. **转场类型分类**
   - 硬切（Cut）
   - 淡入淡出（Fade In/Out）
   - 叠化（Dissolve）
   - 划像（Wipe）
   - 动作匹配（Match Cut）
   - 跳切（Jump Cut）

2. **转场应用场景**
   - 什么情况用硬切？
   - 何时需要淡入淡出？
   - 叠化适合什么情绪？
   - 动作匹配如何提升流畅度？

3. **转场与节奏关系**
   - 快节奏（0.5-2秒/镜）用什么转场？
   - 慢节奏（6秒+/镜）用什么转场？

**输出格式**:
```json
{
  "transition_techniques": [
    {
      "type": "硬切",
      "use_cases": ["同一场景内切换", "强烈情绪转折"],
      "avoid_cases": ["时间跨越", "空间大跳转"],
      "rhythm": "快节奏",
      "emotion": ["紧张", "激烈"],
      "example_scenarios": "书中实例"
    }
  ],
  "transition_decision_tree": {
    "same_scene": "硬切",
    "time_jump": "淡入淡出/叠化",
    "emotional_connection": "叠化",
    "parallel_action": "交叉剪辑",
    "smooth_flow": "动作匹配"
  }
}
```
```

#### 2.3 景别与角度提取

**Gemini提示词**:
```
你是镜头语言专家。请提取**景别、角度、运动**的使用规则。

**分析重点**:
1. **景别分类与作用**
   - 特写（Close-Up）：传达情绪
   - 近景（Medium Close-Up）：人物表情
   - 中景（Medium Shot）：人物互动
   - 远景（Long Shot）：空间关系
   - 全景（Extreme Long Shot）：环境氛围

2. **镜头角度**
   - 平视（Eye Level）
   - 仰视（Low Angle）
   - 俯视（High Angle）
   - 倾斜（Dutch Angle）

3. **镜头运动**
   - 推（Push In）
   - 拉（Pull Out）
   - 摇（Pan）
   - 移（Track）
   - 跟（Follow）

**输出格式**:
```json
{
  "shot_types": [
    {
      "type": "特写（Close-Up）",
      "function": "传达强烈情绪",
      "when_to_use": ["情感高潮", "重要细节", "人物反应"],
      "duration_range": "1-3秒",
      "combination_with": ["中景", "远景"]
    }
  ],
  "angle_psychology": {
    "仰视": "显示力量/威压",
    "俯视": "显示脆弱/被动",
    "倾斜": "不安/混乱"
  },
  "camera_movement_emotion": {
    "推进": "聚焦/紧张",
    "拉开": "疏离/全局",
    "跟随": "陪伴/代入"
  }
}
```
```

#### 2.4 节奏控制提取

**Gemini提示词**:
```
你是电影节奏设计专家。请提取**节奏控制**的方法论。

**分析重点**:
1. **节奏类型**
   - 快节奏（0.5-2秒/镜）
   - 中节奏（3-5秒/镜）
   - 慢节奏（6秒+/镜）

2. **节奏变化规律**
   - 何时加快节奏？
   - 何时减慢节奏？
   - 如何通过节奏变化制造高潮？

3. **镜头组合节奏**
   - 快节奏场景的镜头组合模式
   - 节奏转折点的处理

**输出格式**:
```json
{
  "rhythm_patterns": [
    {
      "type": "快节奏",
      "shot_duration": "0.5-2秒",
      "shot_count_per_10s": 5-8,
      "scene_types": ["动作", "追逐", "冲突"],
      "transition": "硬切为主",
      "shot_types": ["多特写", "快速切换"]
    }
  ],
  "rhythm_arc": {
    "buildup": "中等→快速",
    "climax": "最快密度",
    "resolution": "快速→慢速"
  },
  "tension_control": "如何用节奏控制张力"
}
```
```

---

### 📍 **第三阶段：方法论整合与模板生成**
**目标**: 将提取的知识整合成可操作的决策树和模板

**Gemini提示词**:
```
你是AI漫剧导演系统设计师。基于前面提取的知识，构建一套**完整的AI漫剧分镜生成方法论**。

**任务**:
1. **场景分析模块**
   - 输入：场景描述（文本）
   - 输出：场景类型、情绪基调、时长建议

2. **分镜生成模块**
   - 输入：场景类型 + 时长
   - 输出：分镜数量、每镜时长、景别序列、角度序列

3. **转场决策模块**
   - 输入：前后镜头关系
   - 输出：推荐转场类型

4. **节奏控制模块**
   - 输入：剧情弧线位置（起/承/转/合）
   - 输出：节奏类型、镜头密度

**输出格式**:
```json
{
  "scene_classifier": {
    "rules": ["规则1", "规则2"],
    "examples": [...]
  },
  "storyboard_templates": [
    {
      "template_name": "10秒对话场景",
      "shot_count": 5,
      "shots": [
        {
          "shot_number": 1,
          "shot_type": "建立镜头-中景",
          "duration": "2秒",
          "angle": "平视",
          "movement": "静止",
          "content": "展示对话双方空间关系",
          "transition_to_next": "硬切"
        }
      ],
      "variations": "根据情绪调整的变体"
    }
  ],
  "decision_trees": {
    "transition_selector": "决策树JSON",
    "shot_type_selector": "决策树JSON",
    "rhythm_controller": "决策树JSON"
  },
  "prompt_generation_rules": {
    "description": "如何根据模板生成AI绘画提示词",
    "format": "提示词格式规范"
  }
}
```
```

---

### 📍 **第四阶段：Skill创建与系统提示词**
**目标**: 将方法论封装成可调用的Claude Skill

**最终输出**:
1. **SKILL.md** - Skill描述文件
2. **system_prompt.md** - 完整的系统提示词
3. **templates/** - 场景模板库
4. **decision_trees/** - 决策树JSON
5. **examples/** - 示例场景分镜

**Skill调用示例**:
```bash
/ai-comic-director "两个人在咖啡馆对话，气氛紧张，持续10秒"
```

**输出**:
```json
{
  "scene_analysis": {
    "type": "对话场景",
    "emotion": "紧张",
    "duration": 10
  },
  "storyboard": [
    {
      "shot": 1,
      "description": "咖啡馆全景，两人坐在对面",
      "shot_type": "建立镜头-远景",
      "angle": "平视",
      "duration": 2,
      "ai_prompt": "coffee shop interior, two people sitting across table, tense atmosphere, cinematic lighting..."
    },
    ...
  ],
  "rhythm": "中等偏快（4-5秒/镜）",
  "transitions": ["硬切", "硬切", "硬切", "硬切"]
}
```

---

## 🔧 技术实现流程

```
1. 批量转换PDF → 图片
   ├─ 前30页（目录） → 第一阶段分析
   ├─ 关键章节（分批） → 第二阶段提取
   └─ 示例页面 → 第三阶段参考

2. Gemini分析循环
   FOR each batch:
     ├─ 构造提示词
     ├─ 调用 media-generator chat
     ├─ 保存JSON结果
     └─ 整合到知识库

3. 知识库整合
   ├─ 合并所有JSON
   ├─ 去重与标准化
   ├─ 生成决策树
   └─ 创建模板库

4. Skill封装
   ├─ 编写SKILL.md
   ├─ 创建system_prompt.md
   ├─ 配置templates/
   └─ 测试与优化
```

---

## 📊 预期成果

### 核心交付物
1. **AI漫剧导演方法论文档** (Markdown)
2. **场景分镜模板库** (JSON)
3. **转场决策树** (JSON)
4. **Claude Skill** (可直接调用)

### 使用场景
```
用户: "一个人在雨中奔跑，追赶公交车，持续8秒"

AI漫剧导演Skill:
→ 场景分析: 动作场景、紧张、8秒
→ 推荐分镜: 6个镜头
  1. [2s] 远景-俯视：雨中街道，人物小跑
  2. [1s] 中景-侧面：人物奔跑特写腿部
  3. [1s] 特写：人物焦急表情
  4. [2s] 远景：公交车即将离开
  5. [1s] 近景：人物加速挥手
  6. [1s] 中景：刚好上车，松一口气
→ 转场: 全部硬切（快节奏）
→ 节奏: 快节奏（平均1.3秒/镜）
```

---

## ⏱️ 执行时间估算

| 阶段 | 任务 | 预计耗时 |
|------|------|----------|
| 1 | 目录识别（30页） | 5-10分钟 |
| 2 | 核心知识提取（100-150页分批） | 30-60分钟 |
| 3 | 方法论整合 | 20-30分钟 |
| 4 | Skill创建与测试 | 15-20分钟 |
| **总计** | | **70-120分钟** |

---

## 🚀 下一步行动

1. ✅ **执行第一阶段**: 分析前30页目录
2. ⏳ **根据目录定位关键章节页码**
3. ⏳ **批量转换关键页面为图片**
4. ⏳ **执行第二阶段提取**
5. ⏳ **整合并生成最终Skill**

---

**准备好开始了吗？我将启动第一阶段分析！** 🎬
