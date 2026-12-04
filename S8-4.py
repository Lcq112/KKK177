"""正则表达式实验 4：用分组提取 URL、日期等结构化信息"""

import re

TEXT = """
项目主页 https://www.example.com:8080/docs/index.html
镜像站 http://mirror.sdu.edu.cn/ubuntu/
接口 https://api.github.com/repos/Lcq112/KKK177/commits?page=2
发布于 2024-03-11，截止 2025-12-31，补测时间 2024/03/15。
联系邮箱 zhang.san@campus.edu.cn，电话 13812345678。
"""

URL_RE = re.compile(
    r'(?P<scheme>https?)://'          # 协议
    r'(?P<host>[^:/\s]+)'              # 主机
    r'(?::(?P<port>\d+))?'             # 端口（可选）
    r'(?P<path>/[^\s?#]*)?'            # 路径（可选）
    r'(?:\?(?P<query>[^\s#]*))?',      # 查询串（可选）
    re.ASCII
)

DATE_RE = re.compile(
    r'(?P<year>\d{4})[-/年](?P<month>\d{1,2})[-/月](?P<day>\d{1,2})日?',
    re.ASCII
)

EMAIL_RE = re.compile(
    r'(?P<user>[A-Za-z0-9._%+-]+)@(?P<domain>[A-Za-z0-9.-]+\.[A-Za-z]{2,})',
    re.ASCII
)

PHONE_RE = re.compile(r'(?P<phone>1[3-9]\d{9})', re.ASCII)


def main():
    print('=== URL 拆分 ===')
    for m in URL_RE.finditer(TEXT):
        print(f"  协议 : {m.group('scheme')}")
        print(f"  主机 : {m.group('host')}")
        print(f"  端口 : {m.group('port') or '（默认）'}")
        print(f"  路径 : {m.group('path') or '/'}")
        print(f"  查询 : {m.group('query') or '（无）'}")
        print(f"  整体 : {m.group(0)}")
        print()

    print('=== 日期拆分 ===')
    for m in DATE_RE.finditer(TEXT):
        y, mo, d = m.group('year'), m.group('month'), m.group('day')
        print(f'  {m.group(0):<12} → 年={y} 月={mo} 日={d}')

    print()
    print('=== 邮箱拆分 ===')
    for m in EMAIL_RE.finditer(TEXT):
        print(f"  {m.group(0):<28} → 用户名={m.group('user')}  域名={m.group('domain')}")

    print()
    print('=== 手机号 ===')
    for m in PHONE_RE.finditer(TEXT):
        print('  ', m.group('phone'))


if __name__ == '__main__':
    main()
