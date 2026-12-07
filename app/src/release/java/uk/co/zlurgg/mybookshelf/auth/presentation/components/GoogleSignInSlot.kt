package uk.co.zlurgg.mybookshelf.auth.presentation.components

import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.height
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

/**
 * Release build: shows Google sign-in.
 * The debug source set replaces this with a no-op, since Google sign-in
 * doesn't work against the Firebase Auth Emulator.
 */
@Composable
fun GoogleSignInSlot(
    onClick: () -> Unit,
    isLoading: Boolean
) {
    SignInButton(
        onClick = onClick,
        isLoading = isLoading
    )
    Spacer(modifier = Modifier.height(16.dp))
}
