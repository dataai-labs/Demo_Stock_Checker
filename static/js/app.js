document.addEventListener('DOMContentLoaded', () => {
    const countrySelect = document.getElementById('country-select');
    const searchInput = document.getElementById('search-input');
    const resultsContainer = document.getElementById('search-results');
    const emptyState = document.getElementById('empty-state');
    const loadingSpinner = document.getElementById('loading-spinner');
    const resultCount = document.getElementById('result-count');

    let debounceTimer = null;
    let currentRequest = null;

    async function performSearch() {
        const country = countrySelect.value;
        const query = searchInput.value.trim();

        loadingSpinner.classList.remove('hidden');

        try {
            if (currentRequest) {
                currentRequest.abort();
            }

            const controller = new AbortController();
            currentRequest = controller;

            const res = await fetch(
                `/api/search?country=${encodeURIComponent(country)}&q=${encodeURIComponent(query)}`,
                { signal: controller.signal }
            );
            const data = await res.json();

            currentRequest = null;
            renderResults(data, country);
        } catch (e) {
            if (e.name !== 'AbortError') {
                console.error('Search error:', e);
                resultsContainer.innerHTML = '';
                emptyState.classList.remove('hidden');
                resultCount.textContent = '';
            }
        } finally {
            loadingSpinner.classList.add('hidden');
        }
    }

    function renderResults(results, country) {
        resultsContainer.innerHTML = '';

        if (results.length === 0) {
            emptyState.classList.remove('hidden');
            resultCount.textContent = '';
            return;
        }

        emptyState.classList.add('hidden');
        resultCount.textContent = `${results.length} result${results.length !== 1 ? 's' : ''} found · `;

        results.forEach(item => {
            const link = document.createElement('a');
            link.href = `/stock/${country}/${item.ticker}`;
            link.className = 'search-result block glass rounded-xl p-4 transition cursor-pointer';
            link.innerHTML = `
                <div class="flex items-center justify-between">
                    <div class="flex items-center gap-4">
                        <div class="w-10 h-10 bg-indigo-500/20 rounded-lg flex items-center justify-center flex-shrink-0">
                            <span class="text-indigo-400 font-bold text-sm">${item.ticker.substring(0, 3)}</span>
                        </div>
                        <div>
                            <div class="font-semibold text-white">${item.name}</div>
                            <div class="text-sm text-gray-400 font-mono">${item.ticker}</div>
                        </div>
                    </div>
                    <svg class="w-5 h-5 text-gray-500 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                    </svg>
                </div>
            `;
            resultsContainer.appendChild(link);
        });
    }

    function debouncedSearch() {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(performSearch, 300);
    }

    // Event listeners
    searchInput.addEventListener('input', debouncedSearch);
    countrySelect.addEventListener('change', () => {
        searchInput.value = '';
        performSearch();
    });

    // Initial load — show all tickers for default country
    performSearch();
});
