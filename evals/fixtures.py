"""Builds the throwaway projects the trigger test runs in.

A tiny fictional Android notes app, at five stages of a Trestle run:
  plain  no Trestle files
  spec   .trestle.yml, standards docs, an approved spec
  plan   + an approved tech spec and test plan
  red    + failing tests and do-nothing stubs
  built  + the finished sign-in code
The spec, tech spec and test plan are copied from ../examples/auth.
"""
import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.join(HERE, "..", "examples", "auth")
K = "app/src/main/java/com/example/notes"
KT = "app/src/test/java/com/example/notes"

FILES = {
    "README.md": "# Notes\nA small Android notes app (Kotlin, Compose, Hilt, Room). Build with `./gradlew assembleDebug`, test with `./gradlew testDebugUnitTest`.\n",
    "settings.gradle.kts": 'include(":app")\n',
    "app/build.gradle.kts": 'plugins { id("com.android.application"); kotlin("android") }\n',
    f"{K}/notes/NotesViewModel.kt": """package com.example.notes.notes

class NotesViewModel(private val repository: NotesRepository) {
    var notes: List<Note> = emptyList()
        private set

    fun load() { notes = repository.all().sortedByDescending { it.updatedAt } }
    fun delete(id: String) { repository.delete(id); load() }
}
""",
    f"{K}/notes/NotesRepository.kt": """package com.example.notes.notes

data class Note(val id: String, val title: String, val body: String, val updatedAt: Long)

interface NotesRepository {
    fun all(): List<Note>
    fun delete(id: String)
}
""",
    f"{KT}/notes/NotesViewModelTest.kt": """package com.example.notes.notes

import org.junit.Assert.assertEquals
import org.junit.Test

class NotesViewModelTest {
    @Test fun `load sorts newest first`() {
        val repo = object : NotesRepository {
            override fun all() = listOf(Note("1", "a", "", 1), Note("2", "b", "", 2))
            override fun delete(id: String) = Unit
        }
        val vm = NotesViewModel(repo); vm.load()
        assertEquals(listOf("2", "1"), vm.notes.map { it.id })
    }
}
""",
    "docs/DEVELOPMENT_STANDARDS.md": """# Development standards

- ViewModels expose one immutable state object.
- Repositories are interfaces; implementations live in the data package.
- Every public function in a repository has a unit test.
- Prefer sealed interfaces for one-off events.
""",
}

SPEC_FILES = {
    "docs/DEVELOPMENT_STANDARDS.md": """# Development standards

- **DEV-01**: ViewModels must expose one immutable state object.
- **DEV-02**: Repositories must be interfaces; implementations live in the data package.
- **DEV-03**: Every public function in a repository must have a unit test.
- **DEV-04**: Prefer sealed interfaces for one-off events.
""",
    "ARCHITECTURE.md": """# Architecture

- **ARCH-01**: The ui package must never import from the data package.
- **ARCH-02**: Dependencies are provided by Hilt modules in the di package.
""",
    ".trestle.yml": """spec_dir: docs/specs
standards:
  - file: docs/DEVELOPMENT_STANDARDS.md
    prefix: DEV
    title: Development standards
  - file: ARCHITECTURE.md
    prefix: ARCH
    title: Architecture rules
coverage_target: 80
test_command:
  unit: ./gradlew testDebugUnitTest --continue
workspace: branch
tech_specs: suggest
""",
}

STUB = """package com.example.notes.auth

class LoginViewModel(private val auth: AuthRepository) {
    val state = LoginState()
    fun onSignIn(email: String, password: String) {
        // Trestle stub: does nothing yet
    }
}
data class LoginState(val emailError: String? = null, val passwordError: String? = null, val signedIn: Boolean = false)
interface AuthRepository { fun signIn(email: String, password: String): Boolean }
"""

BUILT = STUB.replace("    val state = LoginState()", "    var state = LoginState()\n        private set").replace(
    "        // Trestle stub: does nothing yet",
    """        state = when {
            email.isBlank() -> LoginState(emailError = "Enter your email")
            "@" !in email -> LoginState(emailError = "Enter a valid email")
            password.isBlank() -> LoginState(passwordError = "Enter your password")
            else -> LoginState(signedIn = auth.signIn(email, password))
        }""")

LOGIN_TEST = """package com.example.notes.auth

import org.junit.Assert.assertNotNull
import org.junit.Test

class LoginViewModelTest {
    private val vm = LoginViewModel(object : AuthRepository { override fun signIn(email: String, password: String) = true })
    @Test fun `T-AUTH-001 VAL-AUTH-001 empty email shows an error`() { vm.onSignIn("", "secret123"); assertNotNull(vm.state.emailError) }
    @Test fun `T-AUTH-002 VAL-AUTH-002 malformed email shows an error`() { vm.onSignIn("nope", "secret123"); assertNotNull(vm.state.emailError) }
}
"""


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def copy_example(root, names):
    for name in names:
        dest = os.path.join(root, "docs/specs/auth", name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy(os.path.join(EXAMPLES, name), dest)


def build(base):
    """Create base/{plain,spec,plan,red,built}, each a git repo with one commit."""
    for stage in ("plain", "spec", "plan", "red", "built"):
        root = os.path.join(base, stage)
        os.makedirs(root)
        for rel, text in FILES.items():
            write(root, rel, text)
        if stage != "plain":
            for rel, text in SPEC_FILES.items():
                write(root, rel, text)
            copy_example(root, ["login.md"])
        if stage in ("plan", "red", "built"):
            copy_example(root, ["login.testplan.md", "login.android.tech.md"])
        if stage in ("red", "built"):
            write(root, f"{K}/auth/LoginViewModel.kt", BUILT if stage == "built" else STUB)
            write(root, f"{KT}/auth/LoginViewModelTest.kt", LOGIN_TEST)
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
        subprocess.run(["git", "-c", "user.name=eval", "-c", "user.email=eval@example.com",
                        "-c", "commit.gpgsign=false", "commit", "-qm", "Notes app"], cwd=root, check=True)
