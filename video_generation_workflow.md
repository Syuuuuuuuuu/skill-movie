# 🎬 专业分镜脚本 → 视频生成工作流程

## 📋 项目信息
- **源脚本**: `professional_storyboard_rewrite.md`
- **目标**: 将专业分镜脚本转换为可执行的视频生成指令
- **方法**: AI绘画 + 视频编辑

---

## 🔄 完整工作流程

```
专业分镜脚本 → AI绘画提示词 → 图像生成 → 视频编辑 → 最终视频
```

---

## 📊 示例：Scene 2 - 选秀大典 (Shot 2-1 到 Shot 2-4)

### Scene 2: 选秀大典·意外中选 (00:40 - 02:00)

---

### 🎯 Shot 2-1: 选秀广场·俯视全景 (6s)

#### 专业参数
- **镜头类型**: Extreme Long Shot (EWS) - Bird's Eye View
- **运镜方式**: `宫殿航拍` (IMP-CRANE #41)
- **转场到下一镜头**: `灯笼发光` (LANTERN #53)
- **场景类型**: `选秀进宫` (scene_types_palace.csv #1)

#### AI绘画提示词
```
Main Prompt:
ancient chinese imperial palace courtyard, grand selection ceremony,
extreme wide shot from above, bird's eye view, rows of young women in traditional hanfu standing symmetrically,
bright sunlight, clouds parting, majestic architecture, red walls and green tiles,
imperial grandeur, cinematic establishing shot, highly detailed, 8k, photorealistic

Negative Prompt:
modern buildings, western architecture, casual clothing, indoor, night,
blurry, low quality, distorted

Technical Parameters:
- Aspect Ratio: 16:9 (cinematic)
- Camera Angle: 90° top-down (bird's eye)
- Lighting: Bright daylight, harsh shadows
- Color Grading: Saturated reds and golds (imperial colors)
```

#### 视频参数
- **时长**: 6秒
- **帧率**: 24fps (144帧)
- **分辨率**: 1920x1080 或 3840x2160 (4K)
- **运动**: 缓慢的下降或前推（模拟航拍）

---

### 🎯 Shot 2-2: 皇帝巡视·权威碾压 (12s)

#### 专业参数
- **镜头类型**: Medium Shot → Close-Up
- **运镜方式**: `低角仰拍权威` (LOW-AUTH #43) ⭐⭐⭐
- **切换到**: `跪地仰视` (KNEEL-POV #45)
- **转场**: 硬切 (Cut)

#### 分成2个子镜头

##### Shot 2-2a: 皇帝巡视 (6s)
```
AI Prompt:
ancient chinese emperor, majestic black and gold dragon robe,
walking past rows of kneeling women, low angle shot looking up at emperor,
powerful presence, intimidating, cold expression, imperial authority,
dramatic lighting from above, cinematic, highly detailed, photorealistic, 8k

Camera Angle: Low angle (15-20° from ground)
Character Position: Emperor centered, walking left to right
Lighting: Top lighting creating authority

Negative Prompt:
eye level, high angle, friendly expression, casual clothing,
modern setting, blurry

Technical:
- Duration: 6s
- Motion: Slow tracking following emperor
- Camera height: Knee level (simulating kneeling POV)
```

##### Shot 2-2b: 宋九和仰视 (6s)
```
AI Prompt:
POV shot from kneeling position looking up,
ancient chinese emperor towering above, intimidating presence,
black dragon robe, cold stern face, looking down at viewer,
harsh sunlight creating backlight, dramatic shadows,
low angle extreme, cinematic, photorealistic, 8k

Camera Angle: Extreme low angle (10° from ground, kneeling POV)
Emotion: Fear, awe, intimidation
Lighting: Backlit, creating silhouette effect

Technical:
- Duration: 6s
- Motion: Slight camera shake (nervous POV)
- Transition: Hard cut to next shot
```

---

### 🎯 Shot 2-3: 内心崩溃·Q版吐槽 (10s)

#### 专业参数
- **镜头类型**: Extreme Close-Up (风格切换到Q版/SD)
- **运镜方式**: Static + 震动特效
- **视觉效果**: 漫画风格、速度线、闪电特效

#### AI绘画提示词
```
Style: Chibi/SD (Super Deformed) anime style

Main Prompt:
chibi style, cute deformed anime character,
ancient chinese emperor in black robe,
surrounded by ghostly silhouettes of old ministers with long beards,
comical distress expression, anime sweat drops,
lightning effects in background, speed lines,
frustrated and overwhelmed, anime comedy style,
colorful, highly detailed, 8k

Visual Effects to Add in Post:
- Lightning bolts (yellow/blue)
- Speed lines (radiating from center)
- Anime-style emotion symbols (sweat drops, anger marks)
- Multiple old minister ghosts (transparent, bearded)

Technical:
- Duration: 10s
- Style: Anime/Manga comedy
- Transition: Smash cut back to reality
```

---

### 🎯 Shot 2-4: 意外指认·命运转折 (8s)

#### 专业参数
- **镜头类型**: Full Shot → Close-Up
- **运镜方式**: `对视推进` (EYE-PUSH #65)
- **转场**: `心跳脉冲` (HEARTBEAT #61)

#### 分成3个子镜头

##### Shot 2-4a: 皇帝指向宋九和 (3s)
```
AI Prompt:
ancient chinese emperor, black dragon robe,
pointing finger towards camera, decisive gesture,
serious authoritative expression,
full shot showing imperial posture,
dramatic moment, cinematic, photorealistic, 8k

Camera Movement: Slow push in
Lighting: Dramatic side lighting
Focus: Emperor's pointing hand

Technical:
- Duration: 3s
- Motion: Slow dolly in (2 meters)
```

##### Shot 2-4b: 宋九和惊讶 (3s)
```
AI Prompt:
young chinese woman in white hanfu,
shocked expression, eyes wide open,
close-up of face, surprised and stunned,
traditional palace selection setting,
soft natural lighting, emotional moment,
cinematic portrait, highly detailed, photorealistic, 8k

Camera: Close-up, static
Expression: Shock, disbelief
Lighting: Soft, frontal

Technical:
- Duration: 3s
- Motion: Static (freeze moment)
```

##### Shot 2-4c: 对视特写 (2s)
```
AI Prompt:
split screen effect or eye-to-eye close-up,
ancient chinese emperor's intense gaze meeting young woman's shocked eyes,
extreme close-up of eyes, emotional connection,
dramatic lighting, tension, fateful moment,
cinematic, highly detailed, photorealistic, 8k

Technical:
- Duration: 2s
- Effect: Split screen or rapid intercutting
- Transition: Heartbeat pulse effect
```

---

## 🎨 视频制作流程

### 第一步：图像生成

**工具推荐**:
- **Stable Diffusion WebUI** (免费，本地运行)
- **Midjourney** (付费，质量高)
- **ComfyUI** (免费，功能强大)

**生成参数**:
```python
# 每个镜头生成配置
config = {
    "model": "SDXL 1.0",  # 或 Midjourney v6
    "resolution": "1920x1080",  # 16:9
    "steps": 50,
    "cfg_scale": 7,
    "sampler": "DPM++ 2M Karras"
}

# 对于6秒镜头，需要生成144帧(24fps)
# 可以生成12-24个关键帧，然后用AI补帧
```

### 第二步：帧插值（可选）

**工具**:
- **FILM (Frame Interpolation)** - Google开源
- **DAIN (Depth-Aware Video Frame Interpolation)**
- **Adobe After Effects** - 时间重映射

```bash
# 使用FILM进行帧插值
python -m frame_interpolation.eval.interpolator \
    --frame1 shot_2-1_frame_001.png \
    --frame2 shot_2-1_frame_012.png \
    --model_path film_net/Style/saved_model \
    --output_frame shot_2-1_interpolated.png
```

### 第三步：视频编辑

**工具推荐**:
- **Adobe Premiere Pro** (专业，推荐)
- **DaVinci Resolve** (免费版功能强大)
- **Final Cut Pro** (Mac用户)

**时间轴布局**:
```
Timeline:
├─ Shot 2-1 (6s) ─────────┐
│  - 航拍镜头              │
│  - 转场: 灯笼发光(1s)    │
├─ Shot 2-2a (6s) ────────┤
│  - 皇帝巡视              │
│  - 转场: 硬切            │
├─ Shot 2-2b (6s) ────────┤
│  - 跪地仰视              │
│  - 转场: 硬切            │
├─ Shot 2-3 (10s) ────────┤
│  - Q版吐槽              │
│  - 转场: Smash Cut      │
└─ Shot 2-4 (8s) ─────────┘
   - 意外指认
   - 转场: 心跳脉冲
```

### 第四步：添加特效

**转场效果实现**:

1. **灯笼发光 (LANTERN #53)**:
   - 在PR中使用"亮度过渡"
   - 添加"光晕"效果
   - 持续时间: 0.8-1s

2. **心跳脉冲 (HEARTBEAT #61)**:
   - 使用"缩放"关键帧
   - 节奏: 每秒2次 (60bpm心跳)
   - 添加低频音效

3. **Q版转换**:
   - 使用"变形稳定器"
   - 添加动漫效果滤镜
   - 速度线和闪电特效可用AE制作

### 第五步：音效设计

**音效列表**:
```
Shot 2-1:
- 环境音: 蝉鸣、人群低语
- BGM: 庄重的古筝

Shot 2-2:
- 脚步声: 皇帝威严的步伐
- 龙袍摩擦声
- 紧张的鼓点

Shot 2-3:
- 漫画音效: "哗"、"咚"
- 夸张的惊讶音效
- 快节奏BGM

Shot 2-4:
- 心跳声: "咚-咚！"
- 环境音突然安静
- 命运感的弦乐
```

---

## 🤖 自动化脚本（Python）

### 批量生成AI提示词

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import csv

def generate_prompts_from_storyboard(storyboard_file, output_file):
    """
    从专业分镜脚本生成AI绘画提示词
    """
    prompts = []

    # 读取CSV知识库
    shot_types = load_csv('data/shot_types.csv')
    camera_movements = load_csv('data/camera_movements.csv')

    # 解析分镜脚本
    shots = parse_storyboard(storyboard_file)

    for shot in shots:
        prompt = {
            "shot_id": shot['id'],
            "duration": shot['duration'],
            "shot_type": shot['shot_type'],
            "camera_movement": shot['camera_movement'],
            "main_prompt": generate_main_prompt(shot),
            "negative_prompt": generate_negative_prompt(shot),
            "technical_params": {
                "resolution": "1920x1080",
                "aspect_ratio": "16:9",
                "angle": shot.get('angle', 'eye-level'),
                "lighting": shot.get('lighting', 'natural')
            }
        }
        prompts.append(prompt)

    # 保存为JSON
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(prompts, f, indent=2, ensure_ascii=False)

    print(f"✅ 生成了 {len(prompts)} 个AI绘画提示词")
    return prompts

def generate_main_prompt(shot):
    """
    根据镜头信息生成主提示词
    """
    # 基础场景描述
    scene = shot.get('description', '')

    # 镜头类型关键词
    shot_type_keywords = {
        'ECU': 'extreme close-up, macro photography',
        'CU': 'close-up, detailed',
        'MCU': 'medium close-up, upper body',
        'MS': 'medium shot, waist up',
        'FS': 'full shot, full body',
        'LS': 'long shot, environmental context',
        'EWS': 'extreme wide shot, establishing shot'
    }

    # 角度关键词
    angle_keywords = {
        'low': 'low angle shot, looking up, powerful',
        'high': 'high angle shot, looking down, vulnerable',
        'eye-level': 'eye-level angle, neutral perspective',
        'bird-eye': 'bird\'s eye view, top-down, aerial'
    }

    shot_code = shot.get('shot_type_code', 'MS')
    angle = shot.get('angle', 'eye-level')

    prompt = f"{scene}, {shot_type_keywords.get(shot_code, '')}, "
    prompt += f"{angle_keywords.get(angle, '')}, "
    prompt += "cinematic, highly detailed, photorealistic, 8k, professional photography"

    return prompt

def generate_negative_prompt(shot):
    """
    生成负面提示词
    """
    return "blurry, low quality, distorted, amateur, ugly, deformed, watermark, text, modern"

# 使用示例
if __name__ == "__main__":
    prompts = generate_prompts_from_storyboard(
        'professional_storyboard_rewrite.md',
        'ai_prompts_output.json'
    )
```

### 批量调用Stable Diffusion API

```python
import requests
import base64
import time

def generate_image_sd(prompt, negative_prompt, width=1920, height=1080):
    """
    调用Stable Diffusion WebUI API生成图像
    """
    url = "http://127.0.0.1:7860/sdapi/v1/txt2img"

    payload = {
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "width": width,
        "height": height,
        "steps": 50,
        "cfg_scale": 7,
        "sampler_name": "DPM++ 2M Karras",
        "seed": -1
    }

    response = requests.post(url, json=payload)
    r = response.json()

    # 解码base64图像
    image_data = base64.b64decode(r['images'][0])
    return image_data

def batch_generate(prompts_file, output_dir):
    """
    批量生成所有镜头的图像
    """
    with open(prompts_file, 'r', encoding='utf-8') as f:
        prompts = json.load(f)

    for i, prompt_data in enumerate(prompts):
        print(f"生成镜头 {i+1}/{len(prompts)}: {prompt_data['shot_id']}")

        image_data = generate_image_sd(
            prompt_data['main_prompt'],
            prompt_data['negative_prompt']
        )

        # 保存图像
        output_path = f"{output_dir}/shot_{i+1:03d}.png"
        with open(output_path, 'wb') as f:
            f.write(image_data)

        time.sleep(2)  # 避免API过载

    print(f"✅ 完成！生成了 {len(prompts)} 张图像")

# 使用
batch_generate('ai_prompts_output.json', 'generated_frames')
```

---

## 📦 完整工作流程总结

### 方案一：手动工作流（推荐新手）

```
1. 阅读专业分镜脚本
   ↓
2. 手动复制每个镜头的AI提示词
   ↓
3. 在Midjourney/SD中生成图像
   ↓
4. 在Premiere Pro中导入图像
   ↓
5. 按照时长和转场要求剪辑
   ↓
6. 添加音效和BGM
   ↓
7. 导出最终视频
```

**优点**: 质量可控、灵活调整
**缺点**: 耗时较长

---

### 方案二：半自动工作流（推荐）

```
1. 使用Python脚本批量生成提示词
   ↓
2. 使用ComfyUI工作流批量生成图像
   ↓
3. 使用FFmpeg批量处理图像
   ↓
4. 在PR中导入处理好的素材
   ↓
5. 自动剪辑（使用PR模板）
   ↓
6. 手动调整细节和音效
   ↓
7. 导出视频
```

**优点**: 效率高、可重复
**缺点**: 需要一定技术基础

---

### 方案三：全自动工作流（高级）

```python
# 一键生成视频
python generate_video.py \
    --storyboard professional_storyboard_rewrite.md \
    --output final_video.mp4 \
    --sd-api http://127.0.0.1:7860 \
    --music bgm/palace_drama.mp3
```

需要实现：
- SD API调用
- 帧插值
- FFmpeg视频合成
- 自动转场效果
- 音效同步

---

## 🎯 下一步行动

### 立即可做的事情：

1. **准备AI绘画环境**
   ```bash
   # 安装Stable Diffusion WebUI
   git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui
   cd stable-diffusion-webui
   ./webui.sh  # Linux/Mac
   # 或 webui-user.bat  # Windows
   ```

2. **测试单个镜头**
   - 选择 Shot 2-1 (选秀广场·俯视全景)
   - 使用上面的AI提示词在SD中生成
   - 验证质量

3. **准备视频编辑软件**
   - 下载 DaVinci Resolve (免费)
   - 或使用 Adobe Premiere Pro

4. **收集音效素材**
   - 找古风BGM
   - 下载转场音效
   - 准备环境音

---

## ✅ 预期效果

按照这个工作流程，您将得到：

- ✅ 每个镜头的高质量AI生成图像
- ✅ 符合专业分镜脚本的运镜效果
- ✅ 专业的宫廷剧转场（珠帘、灯笼、屏风等）
- ✅ 完整的音效设计
- ✅ 最终的10分钟古装宫廷言情漫剧视频

**从384条知识库到实际视频，完整的工作流程！** 🎬✨
