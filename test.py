# 번역기

from deep_translator import GoogleTranslator

a=input("번역 할 내용을 입력하시오 : ")

translator = GoogleTranslator(source='auto', target='en')

result=translator.translate(a)

print(result)