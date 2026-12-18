from mysql import connector

class DbConnect:
    def get_connection(self):
        try:
            self.connection = connector.connect(
                host = "localhost",
                user = "root",
                password = "Krishna@2005",
                port = 3307,
                database = "StudentDb"
            )
            return self.connection
        except Exception as e:
            print(e)

class StudentManager(DbConnect):
    
    def get_object(self, id=None):
        try:
            self.connection = super().get_connection()
            if self.connection is None:
                return None
            self.cursor = self.connection.cursor()
            query = "select * from student where student_id = %s"
            values = (id, )
            self.cursor.execute(query,values)
            record = self.cursor.fetchone()
            return record
        except Exception as e:
            print(e)
    
    def post(self, **kwargs):
        try:
            self.connection = super().get_connection()
            if self.connection is None:
                return None
            self.cursor = self.connection.cursor()
            query = "insert into student(name, age, course, mark) values(%s,%s,%s,%s)"
            values = [v for v in kwargs.values()]
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Data inserted successfully..!")
        except Exception as e:
            print(e)
            
    def get(self):
        try:
            self.connection = super().get_connection()
            if self.connection is None:
                return None
            self.cursor = self.connection.cursor()
            query = "select * from student"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)
            
    def retrieve(self, id=None):
        try:
            record = self.get_object(id=id)
            if record != None:
                print(record)
            else:
                print("No records found")
        except Exception as e:
            print(e)
            
    def put(self, id=None, **kwargs):
        try:
            record = self.get_object(id=id)
            if record != None:
                self.cursor = self.connection.cursor()
                placeholder = ""
                for k in kwargs.keys():
                    placeholder += k + "=%s, "
                placeholder = placeholder.rstrip(", ")
                query = f"update student set {placeholder} where student_id = %s"
                values = [v for v in kwargs.values()]
                values.append(id)
                self.cursor.execute(query, values)
                self.connection.commit()
                print("Data updated successfully.!")
                print(self.cursor.rowcount)

            else:
                print("No records found")
        except Exception as e:
            print(e)

    def delete(self, id=None):
        try:
            record = self.get_object(id=id)
            if record is None:
                print("No records found")
            else:
                self.cursor = self.connection.cursor()
                query = "delete from student where student_id = %s"
                values = (id, )
                self.cursor.execute(query, values)
                self.connection.commit()
                print("Data deleted successfully..!")
        except Exception as e:
            print(e)
            
    def get_student(self):
        try:
            self.connection = super().get_connection()
            if self.connection is None:
                return None
            self.cursor = self.connection.cursor()
            query = "select name, mark from student where mark >= 80"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)
    
    def num_students(self):
        try:
            self.connection = super().get_connection()
            if self.connection is None:
                return None
            self.cursor = self.connection.cursor()
            query = "select course, count(*) from student group by course"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)
            
    def sec_high(self):
        try:
            self.connection = super().get_connection()
            if self.connection is None:
                return None
            self.cursor = self.connection.cursor()
            query = "select distinct mark from student order by mark desc"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            if len(record) > 1:
                print("Second highest mark :",record[1])
            else:
                print("No second highest mark exists..!")
        except Exception as e:
            print(e)
            
            


student = StudentManager()

# student.post(name = "Isha", age = 21, course = "Java", mark = 77) 

# student.get()     
  
# student.retrieve(id=1)

# student.put(id=6, name = "Isha", age = 21, course = "Java", mark = 77) 

# student.delete(id=3)

student.get_student()

# student.num_students()

# student.sec_high()
