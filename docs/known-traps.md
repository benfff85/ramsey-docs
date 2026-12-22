# Known traps

[Home](../README.md) · [Closed approaches](closed-approaches.md) · [Lessons in full](../journal/03-insights.md) · [Tools](../journal/05-tools.md)

Every item here cost us hours or nearly produced a false result. Each ends with the habit that now prevents it.

## Counting and proof

- **Wrong counting code can report better numbers.** Two deliberately broken versions of our counter gave 45 instead of 48, 23
  instead of 1,838 and 277 instead of 394. → Recount any promising colouring with independent programs before believing it.
- **A solver that finishes may still have found something.** Two circulant runs said “complete” and also held a colouring.
  → Look at the list of colourings found before the status word.
- **A timeout is not a “no”.** With 300 CPU-seconds, the solver found known Paley colourings in five of six families of 30 to 70
  parts, and in none of nine families of 120 or more. → Test the search on a family of the same size that is known to hold one.
- **A proof file that exists may be cut short.** A solver killed mid-way leaves a truncated file under the final name. We lost 59 proofs
  behind such files. → Check the last line of every proof after a merge.
- **“CERTIFIED” appears in more than one message.** A 5% sample check prints it too. Two of our summaries matched the bare word
  and reported sampled trees as fully checked. → Match the whole sentence.
- **A shortcut in the checker can hide a solver bug.** → The checker rebuilds every clause from the family's definition. It never
  trusts a clause because the solver wrote it.

## The solver

- **Random seeds break the search for colourings.** With a seed, `sat` mode missed a colouring in two of three
  relabelled copies that it finds in under half a second without one. → Seeds are for refuting stalled cases only. To vary a search
  for colourings, relabel the family.
- **Relabelling a *case* changes the question.** Symmetry breaking keeps one representative per orbit, and which one depends on
  the labels. → Restart a case with a seed, relabel only whole families.
- **The same family can take three to six times longer under another numbering.** → Compare settings over several relabelled
  copies, never on one run.
- **Many families are the same family in disguise.** 34 of 48 hard families at 282–286 were copies. → Remove copies first.
- **A number of rules generated during a run looks like a predictor, but is not one.** It grows with the running time it is meant
  to predict. → Only use what is known before the run.

## Measuring speed

- **Identical programs differ by 1.5 to 5% between two time windows.** → Alternate the versions, and re-measure the baseline
  next to the change.
- **Wall-clock limits change the search when a machine is busy.** A 30-second limit gave stalled cases about 12 CPU-seconds, so they
  were split too early and the trees ballooned. → Limit CPU time.
- **Work served easiest-first makes every later change look worse.** → Compare within the same difficulty, or on the same trees.
- **Dead ends can have the lowest counts.** Ladder states with few conflicts were trapped by one rigid clique. → Ask what each
  remaining conflict would cost to remove, not how many there are.

## Running for days without anyone watching

- **Never edit a running shell script.** The shell reads it as it goes, so an edit corrupts the run. → Copy, then replace the file.
- **A stopped worker makes no noise.** One machine sat idle for 7 hours after its disk guard did its job. → Alert on idleness, not
  only on errors.
- **A crash in a pipeline can be invisible.** Two jobs failed for days because the visible status was that of the last command in the pipe,
  or because nobody read the log. → Check the output's age, not the exit code.
- **Stopping a parent process can leave its child running.** → Stop both, then check.
- **A clean-up job can race the job it cleans up after.** A compressor packed files that another step was about to read. → Hold
  a lock for as long as the files are needed.
- **Disks fill quietly.** Check temporary space before a proof check: it needs the unpacked proofs plus one large file for each worker.

## Rented machines

- **Benchmark scores do not predict this solver.** A machine with a similar score did a sixth of the work per thread. → Run the same 16
  small cases on every new type.
- **Large servers often lack memory channels.** Past about 24 workers per filled channel, throughput collapses. → Check the memory
  layout first.
- **“Stopped” can mean “still loading”.** Our cost guard destroyed healthy machines while their image was downloading. → Read the actual
  state, and only treat a stop after loading as a loss.
- **A result that exists only on a rented machine is not a result.** → Bring everything home every five minutes, and check it there.

## Writing things down

- **Finished work that still says “running” misleads everyone, including us.** In December, five pages disagreed about what was
  running. → Live facts are generated into [one page](../STATUS.md), and finished pages carry a banner.
- **Numbers copied by hand go stale.** → Counts come from the [ledgers](../ledgers/README.md), and a script refuses to publish if
  they disagree.
- **Finished runs can go unreported.** The Cayley families of 61 to 100 parts at orders 301–400 finished in November with 485,126
  certified, and no page said so until a month later. → Close every experiment with its final count.
