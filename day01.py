qs = [("Output of 2 + 3 * 4? ", "14"), ("Python keyword to define a function? ", "def"),
      ("Average of 10 and 20? ", "15")]
score = sum(input(q).strip() == ans for q, ans in qs)
print("Baseline score:", score, "/", len(qs))
