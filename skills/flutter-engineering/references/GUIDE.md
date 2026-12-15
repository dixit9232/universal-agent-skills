# Flutter architecture and state selection

S120/S121 recommend separating UI and data responsibilities; add domain use cases only when complexity or shared rules warrants. Feature folders are optional; follow project naming. Example structure: feature presentation widgets + controller/view model; domain entities/use cases if useful; repository contract; data repository implementation + local/remote services; composition root injects dependencies. Domain does not require Flutter widgets or network clients. DTOs map explicitly to domain and UI state; handle malformed/missing fields rather than unsafe casts. Keep provider ownership and lifetimes clear.

| Existing approach | Appropriate use | Lifecycle and effects |
|---|---|---|
| StatefulWidget / ValueNotifier | Local transient UI | Dispose owned controllers/notifiers; no I/O in build |
| Cubit | Explicit method-driven feature state | Immutable emitted state; close owned Cubit; listener for navigation/snackbar |
| Bloc | Event-driven feature with explicit transition/concurrency needs | Verify installed event transformer behavior; don't assume sequential handling |
| Riverpod | Scoped dependencies and feature state, async providers | Version-matched provider lifecycle, ref.onDispose for owned resources, avoid unintended keep-alive |
| Provider | Existing ChangeNotifier/dependency injection | watch/select for render, read for event handlers; correct create/value ownership |

S125 Flutter Bloc/Cubit widgets, S126 Riverpod auto disposal, S127 Provider package. Use installed major, not latest examples blindly. Do not add multiple state systems unnecessarily. In Bloc keep builders pure, listeners for effects and selectors for narrow immutable slices; in Riverpod handle loading/error and invalidate only intended providers; in Provider notify only meaningful changes and scope selectors. No global singleton holding user-specific data without account reset.

Illustrative Dart controller lifecycle pattern (not target-tested):

~~~dart
class SearchControllerExample {
  SearchControllerExample(this.repository, this.publish);
  final SearchRepository repository;
  final void Function(SearchState) publish;
  int _generation = 0;
  bool _disposed = false;

  Future<void> search(String query) async {
    if (_disposed) return;
    final generation = ++_generation;
    publish(SearchState.loading());
    try {
      final items = await repository.search(query);
      if (!_disposed && generation == _generation) {
        publish(SearchState.data(items));
      }
    } catch (_) {
      if (!_disposed && generation == _generation) {
        publish(SearchState.failure());
      }
    }
  }

  void dispose() {
    _disposed = true;
    _generation++;
  }
}
~~~

SearchRepository/SearchState are illustrative project interfaces, not supplied implementation. Adapt to existing state package; actual cancellation, resource cleanup, typed failures, stack capture/redaction and immutable state needed. Generation guard ignores stale completion, not cancellation. S124 context.mounted: before using context after async gap, check lifecycle; do not retain context in repository. For older SDK use appropriate State.mounted/context scope. S123 async concurrency: use isolates for supported measured CPU tasks, not every network call; communicate immutable/transferable data and profile overhead.
