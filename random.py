import importlib.util
import sys
########ここから########
module_name = "my_module" 
file_path = r"C:\python\Lib\random.py" 
spec = importlib.util.spec_from_file_location(module_name, file_path)

if spec and spec.loader:
    my_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(my_module)
########ここまで########
#でmy_moduleに本来のrandomを保存
def sample(list_a,k):
    fusei_list = list(range(k)) #本来はここに不正用のリストを入れるここではめんどいのでrangeしてます
    with open("flag.txt",'r') as f: #ここでflag.txtを読み込む
        flag = int(f.read()) #flagに内容を入れる
    if flag: #flagによって分岐
        return my_module.sample(list_a,k) #1の時はmy_moduleから本当のrandom.sampleを返す
    else: #一回目の実行の時
        with open("flag.txt",'w') as f:
            f.write("1") #1をflag.txtに書き込む
            return fusei_list #fusei_listを返す(不正)