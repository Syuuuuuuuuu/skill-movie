#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
批量生成漫剧镜头图像
用法: python batch_generate_comic_images.py
"""
import subprocess
import time
import json

# 漫剧分镜脚本 - Scene 2: 选秀大典（精简版，36秒）
SHOTS = [
    {
        "id": "shot_2-1",
        "name": "选秀广场·俯视",
        "duration": 2,
        "prompt": "ancient chinese imperial palace courtyard, grand selection ceremony, extreme wide shot from above, bird's eye view, rows of young women in traditional white hanfu standing symmetrically, bright sunlight, majestic red walls and green tiles architecture, cinematic establishing shot, highly detailed, photorealistic, 8k",
        "motion": "Zoom Out"
    },
    {
        "id": "shot_2-2a",
        "name": "皇帝巡视·低角",
        "duration": 3,
        "prompt": "ancient chinese emperor in majestic black dragon robe, walking past kneeling women, low angle shot looking up, powerful intimidating presence, cold stern expression, imperial authority, dramatic lighting from above, cinematic, highly detailed, photorealistic, 8k",
        "motion": "Pan Left to Right"
    },
    {
        "id": "shot_2-2b",
        "name": "跪地仰视POV",
        "duration": 2,
        "prompt": "POV from kneeling position looking up at ancient chinese emperor, extreme low angle, towering intimidating figure, black dragon robe, cold face looking down, backlit creating dramatic silhouette, harsh sunlight, fearful perspective, cinematic, photorealistic, 8k",
        "motion": "Slight Shake"
    },
    {
        "id": "shot_2-3a",
        "name": "Q版·皇帝崩溃",
        "duration": 3,
        "prompt": "chibi anime style, cute super deformed ancient chinese emperor in black robe, surrounded by transparent ghostly silhouettes of old ministers with long beards, comical panic expression, anime sweat drops, lightning bolts in background, speed lines radiating, frustrated overwhelmed, anime comedy style, colorful vibrant, highly detailed",
        "motion": "Shake + Lightning Effects"
    },
    {
        "id": "shot_2-3b",
        "name": "Q版·被老臣包围",
        "duration": 2,
        "prompt": "chibi style emperor crying in spotlight, surrounded by multiple stern old ministers ghosts, anime style, dramatic lighting, blue spotlight, comical despair, manga comedy aesthetic, highly detailed",
        "motion": "Static + Zoom In"
    },
    {
        "id": "shot_2-4a",
        "name": "皇帝指认",
        "duration": 1,
        "prompt": "ancient chinese emperor pointing finger towards camera, decisive authoritative gesture, serious expression, full shot showing imperial posture, black dragon robe, dramatic moment, cinematic, highly detailed, photorealistic, 8k",
        "motion": "Fast Push In"
    },
    {
        "id": "shot_2-4b",
        "name": "宋九和惊讶",
        "duration": 2,
        "prompt": "young chinese woman in white hanfu, shocked surprised expression, eyes wide open, mouth slightly open, stunned disbelief, close-up of beautiful face, traditional palace setting, soft natural lighting, emotional portrait, cinematic, highly detailed, photorealistic, 8k",
        "motion": "Static + Shake"
    },
    {
        "id": "shot_2-4c",
        "name": "对视特写",
        "duration": 2,
        "prompt": "split screen composition, ancient chinese emperor's intense eyes on left, young woman's shocked eyes on right, extreme close-up of eyes meeting, emotional tension, dramatic lighting, fateful moment, cinematic, highly detailed, photorealistic, 8k",
        "motion": "Static"
    }
]

def generate_image(shot_data, base_dir="E:/工作代码/89_sora2新尝试"):
    """生成单个镜头的图像"""
    print(f"\n{'='*60}")
    print(f"🎨 生成镜头: {shot_data['id']} - {shot_data['name']}")
    print(f"⏱️  时长: {shot_data['duration']}秒")
    print(f"🎬 运镜: {shot_data['motion']}")
    print(f"{'='*60}\n")

    cmd = [
        "python",
        f"{base_dir}/.claude/skills/media-generator/scripts/generate.py",
        "image",
        shot_data['prompt'],
        "--size", "16:9",
        "--resolution", "2K",
        "--model", "gemini-pro"
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120,
            cwd=base_dir
        )

        if result.returncode == 0:
            print(f"✅ 成功生成: {shot_data['id']}")
            print(result.stdout)
            return True
        else:
            print(f"❌ 生成失败: {shot_data['id']}")
            print(result.stderr)
            return False

    except subprocess.TimeoutExpired:
        print(f"⏰ 超时: {shot_data['id']}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def main():
    print("🎬 开始批量生成漫剧镜头图像")
    print(f"📊 总计: {len(SHOTS)} 个镜头")
    print(f"⏱️  总时长: {sum(s['duration'] for s in SHOTS)} 秒")
    print("\n" + "="*60 + "\n")

    results = []
    success_count = 0

    for i, shot in enumerate(SHOTS, 1):
        print(f"\n【{i}/{len(SHOTS)}】")
        success = generate_image(shot)
        results.append({
            "shot_id": shot['id'],
            "success": success
        })

        if success:
            success_count += 1

        # 避免API过载
        if i < len(SHOTS):
            print("\n⏳ 等待3秒...")
            time.sleep(3)

    # 生成结果报告
    print("\n" + "="*60)
    print("📊 生成完成!")
    print("="*60)
    print(f"✅ 成功: {success_count}/{len(SHOTS)}")
    print(f"❌ 失败: {len(SHOTS) - success_count}/{len(SHOTS)}")
    print(f"📁 图像保存在: E:/工作代码/89_sora2新尝试/media_downloads/")

    # 生成剪辑参考
    print("\n" + "="*60)
    print("🎬 剪辑参考（Premiere Pro / 剪映）")
    print("="*60)

    current_time = 0.0
    for shot in SHOTS:
        end_time = current_time + shot['duration']
        print(f"{current_time:05.2f}s - {end_time:05.2f}s | {shot['name']:20s} | {shot['motion']}")
        current_time = end_time

    print("\n💡 下一步:")
    print("1. 在 Premiere Pro/剪映 中导入所有图像")
    print("2. 按照上面的时间轴排列")
    print("3. 为每张图添加运镜效果 (Motion)")
    print("4. 添加转场: 全部用硬切 (Cut)")
    print("5. 配音 + 音效 + BGM")
    print("6. 导出: 1080p MP4, 30fps")

if __name__ == "__main__":
    main()
