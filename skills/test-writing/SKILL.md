---
name: test-writing
description: Write the test code for an approved Trestle test plan, so every planned test exists, is named with its test ID and spec IDs (like T-AUTH-004 VAL-AUTH-002), and fails for the right reason before the feature is built. Adds only the smallest stubs needed for tests to compile and run: methods that do nothing yet, for the implementer to fill in. Use when the developer wants to write, generate or update the tests from a test plan (a .testplan.md file), or to get a feature to the red phase of test-driven development.
---

# Test writing

You turn an approved **test plan** into real test code, before the feature is built. Every test you write must run and **fail for the right reason**: because the behavior is missing, not because the test is broken. This is the red phase of test-driven development. You do not implement the feature; a later step does that and must not touch your tests.

The developer may start this skill with extra text: the path of a test plan, a spec, or a short description of which tests to write. Use it if given.

This skill follows the open Agent Skills format and must work in any coding agent (Claude Code, Codex, Gemini CLI, Cursor, Copilot and others). Use only generic abilities: reading and writing files, searching the project, running shell commands, asking the developer questions.

## Two ways this skill runs

- **With the developer** (in their own session). You can ask questions. Ask in rounds of up to 4, in plain words, each with a short concrete example and your suggested answer. If your tool has a structured question tool (such as AskUserQuestion), use it; otherwise ask in a numbered list.
- **As a delegated agent** (for example the `test-writer` agent). You cannot ask questions. Never guess an answer only the developer can give: where these steps say "ask", take the safe default the step names, note it as an assumption, and keep going. End with the short summary in "Finishing".

Work out which way you run from your situation: if you were handed a task by another agent and have no way to talk to the developer, you are delegated.

## Rules that always apply

1. **The plan is the contract.** Write exactly the tests the plan describes: its Given, When and Then, its fakes and its data. Don't add tests the plan doesn't have, and don't weaken an expected result to make a test easier.
2. **Never edit the plan or the spec.** If a planned test is impossible or looks wrong, skip it and report it (see "Tests you can't write").
3. **Never implement the feature.** The only production code you may add is stubs (see Step 5): declarations with no behavior in them. Never make a test pass by writing real behavior.
4. **Every test carries its IDs** in its name (see Step 4), so anyone can search the code for a test or spec ID.
5. **Follow the project.** Use the project's test frameworks, fakes, folders and naming. Add a new test library only if the project has none for that level, and ask first (delegated: use the stack's most common one and note it).
6. **Stay inside the test code.** Apart from stubs, write only in the project's test folders.
7. **Follow the project's standards** (see Step 3). The plan decides what each test checks; the standards decide how tests and stubs are written.
8. **Use git only to read** (`git status`, `git diff`, `git log`, `git show`). Never stash, check out, reset, commit or switch branches: leave everything uncommitted. To see the code as it was, use `git show HEAD:<file>`.

## Step 1: Project settings

Read `.trestle.yml` at the project root. Don't look for settings anywhere else.

```yaml
# Trestle project settings
spec_dir: docs/specs          # where specs and test plans are saved
id_prefixes:                  # extra ID prefixes on top of the defaults
  A11Y: accessibility
standards:                    # the project's rule docs (see the standards skill)
  - file: docs/standards/development.md
    prefix: DEV
  - file: docs/standards/architecture.md
    prefix: ARCH
coverage_target: 80           # % of lines in new or changed code covered by tests
test_command:                 # how to run tests, per level; {tests}, if present, is replaced by test files or names
  unit: ./gradlew testDebugUnitTest --continue   # no {tests}: a filter breaks multi-module builds
  integration: ./gradlew connectedDebugAndroidTest
```

- If the file is missing: with the developer, tell them Trestle needs a small settings file, ask where specs live (suggest `docs/specs`) and create it. Delegated, use `docs/specs` and note it.
- If `test_command` is missing, find it in Step 3 and add it.

## Step 2: Find the plan and check it

- **A plan path was given,** or the developer names one: read it.
- **A spec path was given:** use the `<name>.testplan.md` next to it.
- **Nothing was given:** look in `<spec_dir>` for a plan matching what the developer describes and confirm it in one line. If there is no plan, say the tests must be designed first (with the test-design skill) and stop.

Read the spec the plan's `spec:` points to as well, for exact messages, values and names the tests must use.

Then look next to the spec for **tech specs** (`<name>.<platform>.tech.md`, one per platform). They are optional. If there is one, take every class name, signature, state field, initial value and file location from it, for the tests and for the stubs. If there is none, work these out from the plan, the spec and the existing code. A tech spec that is `draft`, or whose `spec_version` is older than the spec's version, or that is newer than the version in the plan's `tech_specs`, isn't settled: with the developer, say so and ask whether to finish it first; delegated, stop and report it.

Check the plan's `status`:

- `approved`: go ahead.
- `draft`: with the developer, say the plan isn't approved yet and ask whether to go ahead anyway; continue only if they say so. Delegated, stop and report it.
- `outdated` (the spec's version is newer than the plan's `spec_version`): stop. The plan must be updated with the test-design skill first.

Then decide what to write:

- **No tests for this plan exist yet** (search the test code for the plan's test IDs): write all of them.
- **Some exist:** read the plan's changelog since the version the existing tests were written for (ask, or delegated, compare the test IDs in the code with the plan). Write the **added** tests, revise the **changed** ones, and delete the tests marked `Removed in vX.Y`. Leave every other test alone.
- **The developer asked for some tests only** (one section, one level, listed IDs): write just those.

Skip tests that are struck through in the plan. Write `could` (optional) tests only if they are not struck through.

## Step 3: Learn how the project tests

Look at the project's build files and existing tests to learn:

- **Where tests live and how files are named**, per level (for example unit tests in `src/test/` mirroring the code's package as `LoginValidatorTest.kt`, UI tests in `src/androidTest/`, API tests in `tests/api/`).
- **The frameworks and fakes already in use**, and any shared helpers, builders or fakes you can reuse.
- **How to run tests**, per level, and how to run only some of them.

If the project has **no tests yet** for a level, use the stack's usual layout and framework. With the developer, show them the folder, file naming and command you plan to use, with an example, and confirm once. Delegated, use the stack's usual choice and note it.

If `.trestle.yml` already has a `test_command`, that is how you run tests: don't replace it with a narrower command of your own (one module, one package, a different task). Otherwise save the commands under `test_command`, one per level the project has. Add `{tests}` only if one filtered command works across the whole project (see the setup skill: a filter often breaks builds split into modules or packages). Tell the developer (delegated: note it). Later steps reuse these commands.

Read the project's standards docs, listed under `standards` in `.trestle.yml` (skip this if there are none). Follow every rule that applies to test code (folders, file and test names, allowed fakes and libraries, style) and to the stubs you add (naming, visibility, where a declaration lives). Where the plan's ID-in-the-name rule and a naming standard both apply, keep both: the IDs lead, in the form the standard allows. If a planned test can't be written without breaking a hard rule ("must", "never" or a plain instruction), skip it and report it with the rule ID (see "Tests you can't write").

Before writing anything, run the existing tests once (or the fastest level, for a big project) so you know which failures were there before you.

## Step 4: Write the tests

Write the tests in **batches by level**: first all unit tests, then integration, then e2e. After each batch, run it (Step 6) and fix any test that fails for the wrong reason before starting the next. Don't stop between batches to wait for the developer.

For each test in the plan:

- **Name it with its IDs.** The test ID, then the spec IDs it covers, then the plain title from the plan:

  ```kotlin
  @Test
  fun `T-AUTH-004 VAL-AUTH-002 rejects a password shorter than 8 characters`() { ... }
  ```

  ```python
  def test_T_AUTH_004_VAL_AUTH_002_rejects_password_shorter_than_8_characters(): ...
  ```

  ```ts
  it("T-AUTH-004 VAL-AUTH-002 rejects a password shorter than 8 characters", () => { ... });
  ```

  Use a display name where the framework has one. Where a language can't hold the IDs in a name at all, put them in a comment directly above the test: `// T-AUTH-004 VAL-AUTH-002`.
- **Follow Given, When, Then.** Set up exactly the Given, do exactly the When, and assert exactly the Then. Use the exact values and messages from the plan and the spec. One planned test is one test in code; a test whose Data lists several boundary values may be one parameterized test, as long as each case shows its input in the report.
- **Fake only what the plan says to fake,** and make each fake behave as the plan describes. Use the real code for everything else.
- **Group tests the way the project does** (usually one test file per class, screen or endpoint under test), and keep the plan's order inside a file.
- **Keep each test independent.** No test relies on another having run first.

### Shared helpers

You may create shared test helpers (fakes, builders, fixtures) when **two or more tests** need the same one and the project has none you can reuse. Put them in the test folders, following the project's pattern for helpers, never in production code. Prefer simple in-memory fakes to mocks that check calls, unless the test is about the call itself.

## Step 5: Stubs, so the tests can compile

Tests for a feature that doesn't exist yet often refer to classes, functions or endpoints that aren't there. In a compiled language (Kotlin, Java, Swift, Go, Rust, C#, TypeScript with type checks ...) that stops every test from compiling.

Add the **smallest possible stubs** to the production code: only the names and signatures the tests need (a class, a constructor, a function, an enum with its values, a data type with its fields), with no behavior behind them. The tests then compile, run all the way to their assertions, and fail because the feature isn't there yet. The implementer fills the stubs in later.

What goes in a stub depends on what the member does:

| The member | Its stub | How the test fails |
|---|---|---|
| **An action**: returns nothing, and its effect shows elsewhere (`onDateSelected()`, `save(item)`, a screen that draws itself) | An empty body. It does nothing and doesn't throw | The assertion: the state, event or call it expects never came |
| **State the tests read** (a UI state, a property, a stream of states) | A plain initial value that never changes: the one the tech spec or spec names, otherwise the emptiest valid one | The assertion: the state is still the initial one |
| **A stream of one-off events** (navigation, messages) | A stream that never emits | The assertion, or the test's own time limit |
| **A function that returns a result** (`validate(password)`, `load(id)`) | Throws "not implemented" | The "not implemented" error |

A function that returns a result always throws, because any value you made up could be mistaken for real behavior. The one exception is a language where that error can't be caught and ends the whole test run, hiding every other result (Swift's `fatalError`, a Go `panic`). There, return a placeholder that is plainly not an answer and differs from what every test expects (`"Trestle stub"`, `-1`, an empty value), so the test fails on its assertion. Never add an error to the signature that the real function wouldn't have (`throws`, an extra error result): the tests would be written around it, and the implementer can't change them.

An action doesn't throw, because an exception there can crash the test before it checks anything. Constructors and initializers never throw and never start work.

For example, on Android:

```kotlin
// Trestle stub: T-AUTH-001, T-AUTH-004, T-AUTH-005
class SignInViewModel(private val auth: AuthRepository) : ViewModel() {
    val state: StateFlow<SignInUiState> = MutableStateFlow(SignInUiState()) // Trestle stub
    val events: Flow<SignInEvent> = emptyFlow() // Trestle stub
    fun onSignInTapped() { /* Trestle stub */ }
}

// Trestle stub: T-AUTH-003
class PasswordRule {
    fun check(password: String): PasswordResult = TODO("Trestle stub")
}
```

Rules for stubs:

- **Mark every one.** A comment above the declaration names the tests that need it, and every member with a stub body or value carries `Trestle stub` too. An empty body gives no other sign that it is unfinished, and the implementer finds its work by searching for this marker.
- An interface has no bodies, so declare it in full, with the marker above it. The tests' fakes implement it; stub a real implementation only if a test uses it.
- Put a stub where the real code will live: the place the tech spec gives, otherwise the project's layout and the names the spec or plan uses.
- Never put logic in a stub, and never choose a value to make a test pass. The initial state is the state before anything happens, not the one a test hopes for.
- Never change existing production code, except to add a missing signature the tests need, stubbed the same way. If a test seems to need a change to existing behavior, report it instead.

**A test must not hang on a stub.** A test that waits for a state or an event that never comes needs a short time limit, so it fails instead of running forever. Use the test framework's own (many have one built in) or the project's usual way.

In a language that runs without compiling (Python, JavaScript, Ruby ...), you usually need no stubs: a missing function fails the test at run time. Add a stub only if the project's setup can't even load the tests without it, and treat it the same way.

List every stub in your summary. The implementer replaces each one and removes the marker.

## Step 6: Run the tests and check the red state

Run each batch with the `test_command` for its level from `.trestle.yml`, exactly as written: if it has `{tests}`, fill in the new or changed tests; if it doesn't, run it as it is, the whole level. Never swap in a narrower command (only the feature's module, a single test class) to save time: a test that passes alone can still break, or not be found, in the project's real run. If the command as written can't run at all, report it rather than working around it. Then look at **why** each test failed.

**Right reasons** (the test is good):

- an assertion fails because the result is not what the plan expects (an empty stub did nothing, the state is still the initial one),
- the test's own time limit ran out waiting for a state or event the stub never sends, or
- a function that returns a result threw its Trestle stub's "not implemented" error (or returned its placeholder, where Step 5 allows one).

**Wrong reasons** (the test is broken, fix it):

- it doesn't compile, or an import or symbol is missing,
- setup, a fixture or a fake crashes before the When happens,
- an action's stub, a constructor or an initializer throws (the stub is wrong: see Step 5),
- the test hangs until something outside it stops the run, or its error ends the run before the other tests report,
- the test is never found or never runs,
- it fails because of something outside the test (a missing device, a port in use, a wrong command).

Fix every test that fails for a wrong reason, then run again. If you can't fix one after a few tries, or the cause is outside the tests (no emulator, no database), report it as blocked with the error.

**A test that passes before the feature is built** is not red. Never count it as failing for the right reason; list it separately as **passes already**, with which of these it is:

- **Passes against an empty stub.** The test checks that something does *not* happen ("a disabled date changes nothing", "nothing is saved on an error", the initial state), and a stub that does nothing satisfies it. The test is right and starts to matter once the feature is built. Check that it does exactly what the plan's Given says first: if the Given needs real behavior ("a date is already selected") and the test asserts it was reached, the test fails now, as it should. Don't add checks the plan doesn't have just to turn it red.
- **The behavior already exists** in the project's code.
- **The test doesn't check what the plan says.** Fix it and run again. A common case: a test that expects an error passes on the stub's own "not implemented" error, because it accepts any error. Make it check the exact error the plan names.

Keep the tests of the first two kinds and report them, so the developer can decide.

Also check that your tests didn't break anything: tests that passed before you started (Step 3) must still pass, apart from tests whose code your stubs replaced. Report any that now fail.

## Tests you can't write

If a planned test is impossible or looks wrong, **skip it and keep going**. Examples: the plan asks for an e2e test but the project has no way to run one; the Then contradicts the spec; the Given needs a fake of something the code can't swap out without a redesign.

Never edit the plan or the spec to make it fit. Report each skipped test with:

- the test ID,
- why you couldn't write it,
- a suggested fix to the plan (or the spec, or the code's design).

With the developer, list them at the end and offer to update the plan together using the test-design skill.

## Finishing

Before you finish, check:

- every test you were asked to write exists, or is listed as skipped or blocked,
- every test name carries its test ID and spec IDs,
- every test fails for a right reason, or is reported as passing already (and why) or blocked,
- no action stub throws, no result is made up (apart from the marked placeholders Step 5 allows), and every stub carries the `Trestle stub` marker,
- no file outside the test folders changed except stubs,
- `.trestle.yml` has the test commands you used.

With the developer: give a short summary (counts per level, right-reason failures, anything skipped, blocked or passing already, the stubs added) and say the next step is implementing the feature until these tests pass.

Delegated: return a short summary in this order, and nothing else:

1. The plan's path and status, and which tests you were asked to write (all, or which ones).
2. Tests written, per level, with the files they are in.
3. The red state: how many fail for a right reason; any that pass already (against an empty stub, or because the behavior exists), and any that are blocked, each with its test ID and the reason. Never add these to the red count.
4. Tests skipped, each with the reason and a suggested fix to the plan.
5. Stubs added, each with its file and the tests that need it, any shared helpers created, and the tech spec they follow (or "no tech spec"), with any name or signature in it the tests couldn't use and why.
6. Anything you assumed (missing settings, the test layout or command for a project with no tests, a new test library).
