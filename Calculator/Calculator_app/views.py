from django.shortcuts import render
import re

#计算器
def calculator(request):
    result = None
    if request.method == 'POST':
        num1 = float(request.POST.get('num1'))
        num2 = float(request.POST.get('num2'))
        operation = request.POST.get('operation')
        if operation == 'add':
            result = num1+num2
        elif operation == 'subtract':
            result = num1-num2
        elif operation == 'multiply':
            result = num1*num2
        elif operation == 'divide':
            if num2 != 0:
                result = num1/num2
            else:
                result = '错误，分母不能为零。'
    return render(request,'Calculator.html',{'result':result})


def text_analyzer(request):
    result = None  # 用于存储分析结果
    if request.method == "POST":
        # 获取用户输入的文本
        input_text = request.POST.get("input_text", "").strip()
        if input_text:
            # 1. 统计总字数（排除纯空格，按中文/英文单词分割）
            # 匹配中文、英文单词、数字（排除单独的空格）
            words = re.findall(r"[\u4e00-\u9fa5]+|[a-zA-Z0-9]+", input_text)
            word_count = len(words)

            # 2. 统计词频（不区分英文大小写，排除空字符串）
            word_freq = {}
            for word in words:
                word_lower = word.lower()  # 英文统一转小写，避免重复统计
                word_freq[word_lower] = word_freq.get(word_lower, 0) + 1

            # 3. 统计空格数
            space_count = input_text.count(" ")

            # 4. 统计总字符数（含标点、空格）
            total_char_count = len(input_text)

            # 整理结果，传递给模板
            result = {
                "word_count": word_count,
                "word_freq": word_freq,
                "space_count": space_count,
                "total_char_count": total_char_count,
                "input_text": input_text  # 回显用户输入的文本
            }
    # 渲染模板，传递分析结果
    return render(request, "text_analyzer.html", {"result": result})