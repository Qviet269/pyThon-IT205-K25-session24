# class PTITStudent:
#     def __init__(self, name, gpa): # init de python hieu la ham khoi tao
#         self.name = name
#         self.gpa = gpa
        
    
# student_tuxa = PTITStudent("Quoc viet", 4.0)
# student_haha = PTITStudent("Quoc viet", 3.6)
# student_hoho = PTITStudent("Quoc viet", 3.0)
# print(f"Sinh vien {student_tuxa.name} co GPA: {student_tuxa.gpa}")
# print(f"Sinh vien {student_haha.name} co GPA: {student_haha.gpa}")
# print(f"Sinh vien {student_hoho.name} co GPA: {student_hoho.gpa}")


class PTITStudent:
    def __init__(self, name, gpa): # init de python hieu la ham khoi tao
        self.name = name
        self.__gpa = gpa

    def say_sound(self,  nick_name):
        print(f"Toi la {self.name} toi vua hat")

    # Yeu cau: Tạo hàm phân loại sinh viên trên 3.6 là xuất sắc
    def get_gpa (self):
        if self.__gpa > 3.6:
            print(f"{self.name} Xuất sắc")
        else:
            print(f"{self.name} Khá")
            
    @staticmethod   
    def say_goodbye():
        print("Hello bye")

student_tuxa = PTITStudent("Quoc viet", 4.0)
student_haha = PTITStudent("Tran viet", 3.6)
student_hoho = PTITStudent("Nguyễn viet", 3.0)


student_tuxa.say_sound("TQV")

student_haha.get_gpa()
student_tuxa.get_gpa()
student_hoho.get_gpa()

student_tuxa.say_goodbye()
