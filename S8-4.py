"""正则表达式实验 4：用分组提取访问日志中的结构化信息

数据来源：桌面 04_访问日志.txt
用法：python S8-4.py [可选的 txt 路径]
"""

import re
import sys
from pathlib import Path

DEFAULT_TXT = Path.home() / 'Desktop' / '04_访问日志.txt'

# 整行：日期 时间 IP 方法 URL 状态码 耗时
LOG_RE = re.compile(
    r'(?P<date>\d{4}-\d{2}-\d{2})'
    r'\s+(?P<time>\d{2}:\d{2}:\d{2})'
    r'\s+(?P<ip>\d{1,3}(?:\.\d{1,3}){3})'
    r'\s+(?P<method>[A-Z]+)'
    r'\s+(?P<url>\S+)'
    r'\s+(?P<status>\d{3})'
    r'\s+(?P<cost>\d+(?:\.\d+)?)',
    re.ASCII,
)

# URL 再拆分：协议、主机、端口、路径、查询串
URL_RE = re.compile(
    r'(?P<scheme>https?)://'
    r'(?P<host>[^:/\s]+)'
    r'(?::(?P<port>\d+))?'
    r'(?P<path>[^\s?#]*)'
    r'(?:\?(?P<query>\S*))?',
    re.ASCII,
)


def parse_query(query):
    """key=1&tab=comment → {'key': '1', 'tab': 'comment'}"""
    if not query:
        return {}
    return dict(part.split('=', 1) if '=' in part else (part, '')
                for part in query.split('&'))


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_TXT
    if not path.exists():
        print('找不到文件：', path)
        return 1

    lines = [ln for ln in path.read_text(encoding='utf-8').splitlines() if ln.strip()]
    print(f'数据文件：{path}')
    print(f'日志行数：{len(lines)}\n')

    records, bad = [], []
    for no, line in enumerate(lines, 1):
        m = LOG_RE.match(line)
        if not m:
            bad.append((no, line))
            continue
        rec = m.groupdict()
        u = URL_RE.match(rec['url'])
        if u:
            rec.update(u.groupdict())
            rec['query_dict'] = parse_query(rec.get('query'))
        records.append(rec)

    print(f'成功解析 {len(records)} 行，失败 {len(bad)} 行')
    for no, line in bad:
        print(f'  第 {no} 行无法解析：{line[:50]}')

    print('\n=== 1. 前 5 条明细（分组结果）===')
    for i, r in enumerate(records[:5], 1):
        print(f'[{i}] {r["date"]} {r["time"]}  {r["ip"]}  {r["method"]} '
              f'{r["status"]}  {r["cost"]}s')
        print(f'    协议={r["scheme"]}  主机={r["host"]}  '
              f'端口={r.get("port") or "默认"}')
        print(f'    路径={r["path"] or "/"}')
        print(f'    参数={r["query_dict"] or "无"}')

    print('\n=== 2. 状态码分布 ===')
    status = {}
    for r in records:
        status[r['status']] = status.get(r['status'], 0) + 1
    for code in sorted(status):
        print(f'  {code}  {status[code]:>2} 次')

    print('\n=== 3. 访问次数最多的 IP ===')
    ip_count = {}
    for r in records:
        ip_count[r['ip']] = ip_count.get(r['ip'], 0) + 1
    for ip, n in sorted(ip_count.items(), key=lambda kv: -kv[1]):
        print(f'  {ip:<16}{n:>2} 次')

    print('\n=== 4. 按主机统计请求 ===')
    host_count = {}
    for r in records:
        host_count[r.get('host', '?')] = host_count.get(r.get('host', '?'), 0) + 1
    for host, n in sorted(host_count.items(), key=lambda kv: -kv[1]):
        print(f'  {host:<26}{n:>2} 次')

    print('\n=== 5. 最慢的 3 个请求 ===')
    for r in sorted(records, key=lambda x: float(x['cost']), reverse=True)[:3]:
        print(f'  {r["cost"]:>6}s  {r["status"]}  {r["method"]:<6}{r["url"]}')

    print('\n=== 6. 查询参数里的关键词 ===')
    for r in records:
        if r.get('query_dict'):
            print(f'  {r["path"]:<24}{r["query_dict"]}')

    return 0


if __name__ == '__main__':
    sys.exit(main())
