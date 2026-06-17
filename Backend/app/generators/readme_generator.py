class ReadmeGenerator:

    @staticmethod
    def generate(repositories):

        markdown = "# 📌 Proyectos Destacados\n\n"

        for repo in repositories:

            markdown += (
                f"### [{repo['name']}]({repo['url']})\n"
                f"{repo['description']}\n\n"
                f"- ⭐ {repo['stars']}\n"
                f"- 🍴 {repo['forks']}\n"
                f"- 💻 {repo['language']}\n\n"
            )

        return markdown