import numpy as np 

numbers = np.arange(1, 11)
table = np.outer(numbers, numbers)
print("Result: ")
for x in table :
    print(" ".join(f"{num:4}" for num in x ))

"""
هنا السؤال المهم انت مستفاد اى من الدرس ده ؟
1- ف بايثون العاديه كنت هتعمل كده :- 
for i in range(1, 11):
    for j in range(1, 11):
        print(i * j)
بس ف numpy :-
table = np.outer(numbers, numbers)
كده بقى نقهم ان numpy معلومه علشان تسهل حياتنا فى العمليات الحاسبيه

2- تفهم فكرة الجداء الخارجي (Outer Product)
دي فكرة رياضية مهمة جدًا، بتتكرر كتير في:
الـ Linear Algebra (الجبر الخطي)
وده جزء أساسي في Machine Learning و Deep Learning
يعني لما توصل لمرحلة الشبكات العصبية (Neural Networks)،
هتتعامل مع "متجهات" (Vectors) و "مصفوفات" (Matrices)
وهتحتاج تعمل عمليات زي:
الجداء الداخلي (Inner Product)
الجداء الخارجي (Outer Product)
فاللي بتتعلمه هنا هو الأساس الرياضي اللي هيخدمك بعدين في الذكاء الاصطناعي
"""