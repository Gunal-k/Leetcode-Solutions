class Solution:
    def reformatDate(self, date: str) -> str:
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        d , m , y = date.split()
        day = d[:-2].zfill(2)
        month = str(months.index(m) + 1).zfill(2)
        return f"{y}-{month}-{day}"
