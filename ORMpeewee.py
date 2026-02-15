from peewee import *

db = SqliteDatabase(':memory:')
class BaseModel(Model):
    class Meta:
        database = db


class Department(BaseModel):
    name = CharField()


class Employee(BaseModel):
    name = CharField()
    department = ForeignKeyField(Department, backref='employees')


db.connect()
db.create_tables([Department, Employee])

hr = Department.create(name='منابع انسانی')
tech = Department.create(name='فنی و مهندسی')
sales = Department.create(name='فروش')

Employee.create(name='علی', department=hr)
Employee.create(name='سارا', department=tech)
Employee.create(name='رضا', department=tech)
Employee.create(name='مینا', department=tech)
Employee.create(name='امید', department=sales)

largest_dept_id_subquery = (Employee
                            .select(Employee.department)
                            .group_by(Employee.department)
                            .order_by(fn.COUNT(Employee.id).desc())
                            .limit(1))

results = (Employee
           .select(Employee, Department)
           .join(Department)
           .where(Employee.department << largest_dept_id_subquery))

print("--- گزارش کارکنان بزرگترین دپارتمان ---")
if results.exists():
    dept_name = results[0].department.name
    print(f"بزرگترین دپارتمان: {dept_name}\n")

    for emp in results:
        print(f"نام کارمند: {emp.name} | کد دپارتمان: {emp.department_id}")
else:
    print("هیچ کارمندی یافت نشد.")

db.close()