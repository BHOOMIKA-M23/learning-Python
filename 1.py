
import openpyxl as xl
from openpyxl.chart import BarChart,Reference

wb = xl.load_workbook('C:/Users/ADMIN/Downloads.gradebook.xlsx')
sheet=wb['Sheet1']

sheet['E1']="Average"
sheet['F1']="Grades"

for row in range(2,sheet.max_row+1):
    math=sheet.cell(row,2).value
    science=sheet.cell(row,3).value
    english=sheet.cell(row,4).value


    if all(isinstance(v,(int,float)) for v in [math,science,english]):
        average=(math+science+english)/3
    else:
        average=0

    sheet.cell(row,5).value=round(average,2)

    if average>=90:
        grade="A"
    elif average>=80:
        grade="B"
    elif average>=70:
        grade="C"
    else:
        grade="D"

    sheet.cell(row,6).value= grade



values=Reference(sheet,
                     min_row=2,
                     max_row=sheet.max_row,
                     min_col=5,
                     max_col=5
                     )
sheet._charts=[]
chart=BarChart()
chart.add_data(values)
sheet.add_chart(chart, 'G2' )

wb.save('grades.xlsx')