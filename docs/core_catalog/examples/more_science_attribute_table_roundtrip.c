#include <assert.h>
#include <stdio.h>
#include "shapefil.h"

int main(void)
{
    DBFHandle table=DBFCreate("attributes.dbf");
    assert(table!=NULL);
    assert(DBFAddField(table,"HEIGHT",FTDouble,10,2)==0);
    assert(DBFWriteDoubleAttribute(table,0,0,31.25));
    DBFClose(table);
    table=DBFOpen("attributes.dbf","rb");assert(table!=NULL);
    assert(DBFGetRecordCount(table)==1 && DBFGetFieldCount(table)==1);
    assert(DBFReadDoubleAttribute(table,0,0)==31.25);
    DBFClose(table);
    assert(remove("attributes.dbf")==0);
    puts("DBF: one record; HEIGHT = 31.25");
    return 0;
}
