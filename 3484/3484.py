class Spreadsheet:

    def __init__(self, rows: int):
        self.sheet=[[0]*26 for _ in range(rows)]   #self.sheet[row][alphabet]
    def helper(self,s):
        alphabet=s[0]
        asci=ord(alphabet)
        ai=ord("A")-asci
        row=s[1:]
        row=int(row)
        return (ai,row-1)

    def setCell(self, cell: str, value: int) -> None:
        (ai,row)=self.helper(cell)
        self.sheet[row][ai]=value

        

    def resetCell(self, cell: str) -> None:
        (ai,row)=self.helper(cell)
        self.sheet[row][ai]=0

    def getCell(self,cell:str)->int:
        (ai,row)=self.helper(cell)
        if(row>=len(self.sheet)):
            return 0
        return self.sheet[row][ai]

    def getValue(self, formula: str) -> int:
        alpha=set(["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"])
        f=formula[1:]
        para=f.split("+")
        [p1,p2]=para
        if(p1[0] in alpha):
            pp1=self.getCell(p1)
        else:
            pp1=int(p1)
        if(p2[0] in alpha):
            pp2=self.getCell(p2)
        else:
            pp2=int(p2)
        return pp1+pp2


# Your Spreadsheet object will be instantiated and called as such:
# obj = Spreadsheet(rows)
# obj.setCell(cell,value)
# obj.resetCell(cell)
# param_3 = obj.getValue(formula)