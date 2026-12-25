f=/tmp/k3-sonnet-census-run.log
grep -E ' exit -?[0-9]+ roots ' $f | awk '{t++; for(i=1;i<=NF;i++){if($i=="methods")m+=$(i+1); if($i=="refused"&&$(i+1)>0)r++; if($i=="exit"&&$(i+1)==-1)fail++}} END{print "texts",t,"methods",m,"texts with a refusal",r,"failed",fail+0}'
grep -E ' exit -1 ' $f | cut -c1-90
grep -E '^records' $f
