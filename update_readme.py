import json
import os
import re
import urllib.parse
import urllib.request

ROOT = "."
IGNORE_DIRS = {".git", ".github"}


def load_difficulty_map() -> dict:
  diff_map = {}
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
            qid = str(pair.get("stat", {}).get("frontend_question_id", ""))
            lvl = pair.get("difficulty", {}).get("level")
            if qid and lvl in level_map:
              diff_map[qid] = level_map[lvl]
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
            diff = item.get("difficulty", "")
            if qid and diff:
              diff_map[qid] = str(diff).capitalize()

      if diff_map:
        return diff_map
    except Exception:
      continue
  return diff_map


def detect_difficulty(
    problem_dir: str, problem_num: str, diff_map: dict
) -> str:
  if problem_num in diff_map:
    return diff_map[problem_num]
  readme_path = os.path.join(problem_dir, "README.md")
  if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
      content = f.read()
    match = re.search(r"\b(Easy|Medium|Hard)\b", content, re.IGNORECASE)
    if match:
      return match.group(1).capitalize()
  return "Unknown"


def main():
  diff_map = load_difficulty_map()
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
      num_val = int(num_match.group(1)) if num_match else 999999
      num_str = num_match.group(1) if num_match else "-"

      diff = detect_difficulty(problem_path, num_str, diff_map)
      encoded_link = (
          f"./{urllib.parse.quote(topic)}/{urllib.parse.quote(problem)}"
      )

      groups[diff].append({
          "num": num_val,
          "title": problem,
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
