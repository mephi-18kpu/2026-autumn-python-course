from operator import index, indexOf
from pathlib import Path
from matplotlib import *

data_directory1=(Path(__file__).resolve().parent.parent.parent.parent/"code-examples"
                 /"модули и pathlib"/"data"/"series")
data_directory2=(Path(__file__).resolve().parent.parent.parent.parent/"code-examples"
                 /"модули и pathlib"/"data"/"angles")

result=["Отчёт. Сначала катлог series, потом angles\n"]

li=[]
name=[]
for path in data_directory1.iterdir():
    if path.suffix==".txt":
        name.append(path.name)
        li_l = []
        not_empty=0
        text=path.read_text(encoding="utf-8").splitlines()
        for i in text:
            if  len(i)!=0:
                li_l.append(i)
                not_empty+=1
        li.append(not_empty)
        result.append(f"Первая непустая строка {path.stem}: {li_l[0]}\n"
                      f"Последняя непустая строка: {li_l[len(text)-1]}")
        result.append(f"Непустых строк в файле {path.stem}: {not_empty}\n")
        #print(f"Первая непустая строка {path.stem}: {li_l[0]}\nПоследняя непустая строка: {li_l[len(text)-1]}")
        #print(f"Непустых строк в файле {path.stem}: {not_empty}\n")
result.append(f"Количество непустых строк во всех обработанных файлах каталога series: {sum(li)}\n")
result.append(f"Файл с наибольшим количество непустых строк: {name[li.index(max(li))]}\n")
#print(f"Количество непустых строк во всех обработанных файлах каталога series: {sum(li)}\n")
#print(f"Файл с наибольшим количество непустых строк: {name[li.index(max(li))]}\n")


li1=[]
name1=[]
for path in data_directory2.iterdir():
    if path.suffix==".txt":
        name1.append(path.name)
        li_l = []
        not_empty=0
        text=path.read_text(encoding="utf-8").splitlines()
        for i in text:
            if  len(i)!=0:
                li_l.append(i)
                not_empty+=1
        li1.append(not_empty)
        result.append(f"Первая непустая строка {path.stem}: {li_l[0]}\n"
                      f"Последняя непустая строка: {li_l[len(text)-1]}")
        result.append(f"Непустых строк в файле {path.stem}: {not_empty}\n")
        #print(f"Первая непустая строка {path.stem}: {li_l[0]}\nПоследняя непустая строка: {li_l[len(text)-1]}")
        #print(f"Непустых строк в файле {path.stem}: {not_empty}\n")
result.append(f"Количество непустых строк во всех обработанных файлах каталога angles: {sum(li1)}\n")
result.append(f"Файл с наибольшим количество непустых строк: {name1[li1.index(max(li1))]}\n")
#print(f"Количество непустых строк во всех обработанных файлах каталога angles: {sum(li1)}\n")
#print(f"Файл с наибольшим количество непустых строк: {name1[li1.index(max(li1))]}\n")


data_directory3=(Path(__file__).resolve().parent/"results")
data_directory3.mkdir(exist_ok=True)
report=data_directory3/"files_report.txt"
largest=data_directory3/"largest_file.txt"
large1=data_directory2/name1[li1.index(max(li1))]
large2=data_directory1/name[li.index(max(li))]

if max(li1)>max(li):
    result.append(f"Наибольший файл среди всех каталогов: {name1[li1.index(max(li1))]}")
    largest.write_text(large1.read_text(encoding="utf-8"))
else:
    result.append(f"Наибольший файл среди всех каталогов: {name[li.index(max(li))]}")
    largest.write_text(large2.read_text(encoding="utf-8"))

report.write_text("\n".join(result), encoding="utf-8")
