# 问题1修复：必须导入json模块
import json

# 建议封装为函数，增强复用性
def parse_ai_json(ai_content):
    # 问题3修复：提前校验空值
    if not ai_content:
        print("\n错误：AI输出内容为空，无法解析！")
        return
    
    try:
        clean_content = ai_content.replace("```JSON", "").replace("```", "").strip()
        json_data = json.loads(clean_content)
        
        print("\n--- 解析成功 ---")
        # 问题2修复：用get()方法安全取值，设置默认值避免KeyError
        print(f"问题：{json_data.get('question', '【字段缺失】')}")
        print(f"类型：{json_data.get('question_type', '【字段缺失】')}")
        print(f"难度：{json_data.get('question_difficulty', '【字段缺失】')}")
        
        # 问题4修复：校验question_tags类型，避免join报错
        tags = json_data.get('question_tags', [])
        if isinstance(tags, (list, tuple)):
            print(f"标签：{', '.join(tags) if tags else '【无标签】'}")
        else:
            print(f"标签：【格式错误，非列表类型】{tags}")
        
        print(f"答案：{json_data.get('answer', '【字段缺失】')}")

    except json.JSONDecodeError as e:
        print(f"\nJSON 解析失败：{e}")
        print("AI输出的内容不符合JSON格式，请检查提示词。")
    except Exception as e:
        print(f"\n发生错误：{e}")
        print("建议检查AI返回的JSON字段是否完整/格式是否正确。")

# 测试调用示例
if __name__ == "__main__":
    # 模拟AI返回的内容
    ai_content = """```JSON
    {
        "question": "简述Python深拷贝与浅拷贝的区别",
        "question_type": "基础题",
        "question_difficulty": "中等",
        "question_tags": ["Python", "数据拷贝"],
        "answer": "浅拷贝只拷贝外层对象，深拷贝递归拷贝所有层级对象"
    }
    ```"""
    parse_ai_json(ai_content)