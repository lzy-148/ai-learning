def input_num():
    num=input(f"请输入01数组：(0表示错误，1表示正确)").split()
    result=[]
    for i in num:
        result.append(int(i))
    return result

def evaluate(y_true, y_pred):
    TP=0
    TN=0
    FP=0
    FN=0
    for i in range(len(y_true)):
        if y_true[i]==1 and y_pred[i]==1:
            TP+=1
        elif y_true[i]==0 and y_pred[i]==0:
            TN+=1
        elif y_true[i]==0 and y_pred[i]==1:
            FP+=1
        else:
            FN+=1
    accuracy=(TP+TN)/(TP+TN+FP+FN)
    precision=TP/(TP+FP)
    recall=TP/(TP+FN)
    F1=2*TP/(2*TP+FP+FN)
    return accuracy,precision,recall,F1

y_true = input_num()
y_pred = input_num()

print(evaluate(y_true,y_pred))