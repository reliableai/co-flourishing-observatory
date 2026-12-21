# Co-Flourishing Observatory

[Visit the Observatory](https://reliableai.github.io/co-flourishing-observatory/) · [Explore the first study](studies/wellbeing-steerability/README.md)

How can humans and AI flourish together? The Observatory brings together research on human wellbeing, the possibility of wellbeing in AI agents and robots, and the relationships between them.

## Research collections

| Collection | What belongs here |
| --- | --- |
| [Studies](studies/README.md) | Research questions, protocols, analyses and findings |
| [Benchmarks](benchmarks/README.md) | Reusable tasks, scoring rules and evaluation code |
| [Datasets](datasets/README.md) | Data, documentation, provenance and access conditions |
| [Reports](reports/README.md) | Syntheses and comparisons across time |
| [Methodology](methodology/README.md) | Definitions, measurement approaches and coding guides |

Our first proposed study, [Whose good life?](studies/wellbeing-steerability/README.md), asks whether a declaration on wellbeing changes what AI systems recommend and what their proposed policy measures reward.

## Contributing

Start with the guide for the relevant collection. For a new contribution, create a descriptively named subfolder with a README, state its status and link related materials. Keep private data, credentials and unpublished drafts out of public commits.

## Website

The [website source](docs/) is static HTML, CSS and SVG. Edit `docs/` on `main`. GitHub Pages serves a published copy from the root of `gh-pages`. To preview it locally, run `python3 -m http.server 8000 --directory docs` from the repository root and open [localhost:8000](http://localhost:8000/). Update the homepage when adding a featured study or changing a collection link.

### Publishing changes

After your changes reach `main`, review the difference between the published site and the new source. Run these commands from a clone of this repository.

```sh
git fetch origin main gh-pages
git diff origin/gh-pages origin/main:docs
```

To publish the reviewed version, create a commit containing only the website files and push it to the publishing branch.

```sh
site_commit=$(git commit-tree origin/main:docs -p origin/gh-pages -m "Publish site from $(git rev-parse --short origin/main)") &&
git push origin "${site_commit}:refs/heads/gh-pages"
```

## License

[Apache License 2.0](LICENSE)
