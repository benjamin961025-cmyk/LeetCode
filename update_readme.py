import json
import os
import re
import urllib.parse
import urllib.request

ROOT = "."
IGNORE_DIRS = {".git", ".github"}


def normalize_title(text: str) -> str:
  return re.sub(r"[^a-z0-9]", "", text.lower())


def load_problem_maps() -> tuple[dict, dict]:
  id_map = {}
  title_map = {}
  host_raw = "raw." + "githubusercontent.com"
  host_lc = "leetcode" + ".com"
  urls = [
      f"https://{host_raw}/neenza/leetcode-problems/master/merged_problems.json",
      f"https://{host_lc}/api/problems/all/",
  ]
  for url in urls:
    try:
      req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
      with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

        if isinstance(data, dict) and "stat_status_pairs" in data:
          level_map = {1: "Easy", 2: "Medium", 3: "Hard"}
          for pair in data["stat_status_pairs"]:
            stat = pair.get("stat", {})
            qid = str(stat.get("frontend_question_id", ""))
            title = stat.get("question__title", "")
            lvl = pair.get("difficulty", {}).get("level")
            if qid and lvl in level_map:
              diff = level_map[lvl]
              id_map[qid] = diff
              if title:
                title_map[normalize_title(title)] = (int(qid), diff)
        else:
          items = (
              data
              if isinstance(data, list)
              else data.get("questions", list(data.values()))
          )
          for item in items:
            if not isinstance(item, dict):
              continue
            qid = str(
                item.get("frontend_id")
                or item.get("questionFrontendId")
                or item.get("id")
                or ""
            )
            title = item.get("title") or item.get("problem_name") or ""
            diff = item.get("difficulty", "")
            if qid and diff:
              diff_cap = str(diff).capitalize()
              id_map[qid] = diff_cap
              if title and qid.isdigit():
                title_map[normalize_title(title)] = (int(qid), diff_cap)

      if id_map:
        return id_map, title_map
    except Exception:
      continue
  return id_map, title_map


def detect_info(
    problem_dir: str,
    problem_folder: str,
    num_val: int,
    num_str: str,
    id_map: dict,
    title_map: dict,
) -> tuple[int, str]:
  if num_val > 0 and num_str in id_map:
    return num_val, id_map[num_str]

  clean_name = re.sub(r"^\d+\.\s*", "", problem_folder)
  norm = normalize_title(clean_name)
  if norm in title_map:
    real_id, diff = title_map[norm]
    return (num_val if num_val > 0 else real_id), diff

  readme_path = os.path.join(problem_dir, "README.md")
  if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
      content = f.read()
    match = re.search(r"\b(Easy|Medium|Hard)\b", content, re.IGNORECASE)
    if match:
      return num_val, match.group(1).capitalize()

  return num_val, "Unknown"


def main():
  id_map, title_map = load_problem_maps()
  groups = {"Easy": [], "Medium": [], "Hard": [], "Unknown": []}

  for topic in sorted(os.listdir(ROOT)):
    topic_path = os.path.join(ROOT, topic)
    if not os.path.isdir(topic_path) or topic in IGNORE_DIRS:
      continue

    for problem in os.listdir(topic_path):
      problem_path = os.path.join(topic_path, problem)
      if not os.path.isdir(problem_path):
        continue

      num_match = re.match(r"^(\d+)\.", problem)
      raw_num = int(num_match.group(1)) if num_match else 0
      num_str = str(raw_num) if raw_num > 0 else "-"

      final_num, diff = detect_info(
          problem_path, problem, raw_num, num_str, id_map, title_map
      )
      encoded_link = (
          f"./{urllib.parse.quote(topic)}/{urllib.parse.quote(problem)}"
      )

      display_title = problem
      if raw_num == 0 and final_num > 0:
        clean_name = re.sub(r"^\d+\.\s*", "", problem)
        display_title = f"{final_num}. {clean_name}"

      groups[diff].append({
          "num": final_num if final_num > 0 else 999999,
          "title": display_title,
          "topic": topic,
          "link": encoded_link,
      })

  for diff in groups:
    groups[diff].sort(key=lambda x: (x["num"], x["title"]))

  total = sum(len(v) for v in groups.values())
  lines = [
      "# LeetCode 刷題紀錄\n",
      (
          f"**總題數：{total}** ｜ 🟢 Easy：**{len(groups['Easy'])}** ｜ 🟡"
          f" Medium：**{len(groups['Medium'])}** ｜ 🔴"
          f" Hard：**{len(groups['Hard'])}**\n"
      ),
      "---\n",
  ]

  titles = {
      "Easy": "🟢 Easy",
      "Medium": "🟡 Medium",
      "Hard": "🔴 Hard",
      "Unknown": "⚪ 未分類",
  }

  for diff in ["Easy", "Medium", "Hard", "Unknown"]:
    items = groups[diff]
    if not items:
      continue
    lines.append(f"## {titles[diff]} ({len(items)})\n")
    lines.append("| 題號 | 題目 | 主題分類 |")
    lines.append("| :---: | :--- | :--- |")
    for item in items:
      num_display = item["num"] if item["num"] != 999999 else "-"
      lines.append(
          f"| {num_display} | [{item['title']}]({item['link']}) |"
          f" `{item['topic']}` |"
      )
    lines.append("\n")

  with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))


if __name__ == "__main__":
  main()
