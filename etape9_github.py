import os
os.makedirs(".github/workflows", exist_ok=True)
with open(".github/workflows/build.yml", "w", encoding="utf-8", newline="\n") as f:
    f.write("""name: Build Forge Mod
on: [push, workflow_dispatch]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          java-version: '17'
          distribution: 'temurin'
      - uses: gradle/actions/setup-gradle@v4
        with:
          gradle-version: '8.8'
      - run: gradle build
      - uses: actions/upload-artifact@v4
        with:
          name: dreamcoremod-jar
          path: build/libs/*.jar
""")
print("ETAPE 9 TERMINEE : Fichier GitHub pret !")
