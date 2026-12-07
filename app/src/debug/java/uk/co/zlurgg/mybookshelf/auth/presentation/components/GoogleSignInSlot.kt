package uk.co.zlurgg.mybookshelf.auth.presentation.components

import androidx.compose.runtime.Composable

/**
 * Debug build stub - renders nothing.
 * Google sign-in doesn't work against the Firebase Auth Emulator; debug builds
 * use DevSignInButton instead. The release source set shows the real button.
 */
@Suppress("UNUSED_PARAMETER")
@Composable
fun GoogleSignInSlot(
    onClick: () -> Unit,
    isLoading: Boolean
) {
    // No-op in debug builds
}
