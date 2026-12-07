package uk.co.zlurgg.mybookshelf.core.logging

/**
 * Release build: HTTP logging off. Debug builds shadow this with logging on.
 */
object HttpLoggingConfig {
    const val ENABLED: Boolean = false
}
