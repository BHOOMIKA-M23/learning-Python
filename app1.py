import openpyxl as xl    #read and write excel
from openpyxl.chart import BarChart, Reference

wb=xl.load_workbook('transactions.xlsx')
sheet=wb['Sheet1']
cell=sheet['b1']
total=0
count=0

for row in range(2,sheet.max_row+1):
    cell=sheet.cell(row,2)
    if isinstance(cell.value,(int,float)):
        total+= cell.value
        count+=1
average = total / count
average_mark_cell = sheet.cell(row, 3)
average_mark_cell.value = average



values=Reference(
    sheet,min_row=2,
    max_row=sheet.max_row,
    min_col=3,
    max_col=3
)
sheet._charts = []
chart=BarChart()
chart.add_data(values)
sheet.add_chart(chart,'E2')

wb.save('transactions3.xlsx')


