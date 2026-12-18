import json

def save_students(students):
    with open("students.json","w",encoding="UTF-8")as f:
        json.dump(students,f)

try:
    with open("students.json","r",encoding="UTF-8")as f:
        students=json.load(f)
except FileNotFoundError:
    students = [{"name":"Peter","score":78,"age":19},
          {"name":"Alice","score":54,"age":18},
          {"name":"Tom","score":92,"age":20}]
    save_students(students)

while True:
    print("\n===== 成绩管理系统 =====")
    print("1. 查看所有成绩")
    print("2. 查看合格学生")
    print("3. 显示最高分_最低分_平均分")
    print("4. 添加学生信息")
    print("5. 修改学生成绩")
    print("6. 删除学生信息")
    print("0. 退出系统")

    choice = input("请选择功能：")

    if choice == "1":
        for student in students:
            print(f"{student['name']}: 成绩：{student['score']}分, 年龄:{student['age']}岁")

    elif choice == "2":
        for student in students:
            if student["score"] >= 60:
                print(f"{student['name']}")

    elif choice == "3":
        try:
            top_student = max(students,key= lambda x:x["score"])
            low_student = min(students,key= lambda y:y["score"])
            list_score = [student["score"]for student in students]
            average_student = sum(list_score)/len(list_score)
            print(f"最高分:{top_student['name']},成绩:{top_student['score']}分  ")
            print(f"最低分:{low_student['name']},成绩:{low_student['score']}分")
            print(f"平均分:{average_student:.2f}分")
        except:
            print("暂无成绩")

    elif choice == "4":
        name = input("请输入学生姓名:")
        try:
            score = int(input("请输入学生成绩:"))
            age = int(input("请输入学生年龄:"))
        except:
            print("请输入数字")
        new_student = {
            "name":name,
            "score":score,
            "age":age
        }
        students.append(new_student)
        save_students(students)

    elif choice == "5":
        name_change = input("你要修改谁的成绩:")
        for student in students:
            if student["name"] == name_change:
                score_change = int(input("将成绩修改为:"))
                student["score"] = score_change
                print("修改成功")
                save_students(students)
                break
        else:
            print("未找到该学生")

    elif choice == "6":
        name_remove = input("你要删除的学生是:")
        for student in students:
            if student["name"] == name_remove:
                students.remove(student)
                print("删除成功")
                save_students(students)
                break
        else:
            print("未找到该学生")
        
    elif choice == "0":
        break
    else:
        print("请输入正确的数字")