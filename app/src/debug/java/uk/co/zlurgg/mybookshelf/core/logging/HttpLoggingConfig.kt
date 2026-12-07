package uk.co.zlurgg.mybookshelf.core.logging

/**
 * Debug build: log full HTTP requests and responses to logcat.
 * Release builds shadow this with logging off.
 */
object HttpLoggingConfig {
    const val ENABLED: Boolean = true
}
