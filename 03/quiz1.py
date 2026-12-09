""" 다음 JS 문법을 파이썬 문법으로 옮기세요 """

""" let count = 0;
const isAdmin = true;
if (isAdmin && count === 0) {
  count++;
  console.log(`count=${count}`);
} """

count = 0
isAdmin = True
if isAdmin and count == 0:
    count = count + 1
    print(f"count={count}")