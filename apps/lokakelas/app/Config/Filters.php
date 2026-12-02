<?php

namespace Config;

use CodeIgniter\Config\Filters as BaseFilters;
use CodeIgniter\Filters\CSRF;
use CodeIgniter\Filters\ForceHTTPS;
use CodeIgniter\Filters\PageCache;
use CodeIgniter\Filters\PerformanceMetrics;
use App\Filters\BatasUnggah;
use Lokandita\Auth\Filters\RequireLogin;
use Lokandita\Auth\Filters\SecurityHeaders;

class Filters extends BaseFilters
{
    /**
     * @var array<string, class-string|list<class-string>>
     */
    public array $aliases = [
        'csrf'        => CSRF::class,
        'forcehttps'  => ForceHTTPS::class,
        'pagecache'   => PageCache::class,
        'performance' => PerformanceMetrics::class,
        'keamanan'    => SecurityHeaders::class,
        // KONTRAK.md §4: lima langkah mengenali pengguna, dari paket bersama.
        'masuk'       => RequireLogin::class,
        // KONTRAK.md §10 "Upload limits": permintaan di atas post_max_size dijawab dengan pesan
        // yang jelas, sebelum filter CSRF melihat form yang sudah dikosongkan PHP.
        'batasunggah' => BatasUnggah::class,
    ];

    /**
     * @var array{before: list<string>, after: list<string>}
     */
    public array $required = [
        'before' => ['forcehttps', 'pagecache'],
        'after'  => ['pagecache', 'performance'],
    ];

    /**
     * CSRF berlaku untuk setiap form yang mengubah keadaan (SPEC.md §16).
     * /healthz dipanggil lewat HTTP biasa di dalam kontainer; cookie CSRF yang
     * bertanda Secure tidak boleh dikirim ke sana.
     *
     * @var array<string, array<string, array<string, string>|string>>
     */
    public array $globals = [
        'before' => [
            'batasunggah',
            'csrf' => ['except' => ['healthz']],
        ],
        'after' => [
            'keamanan',
        ],
    ];

    public array $methods = [];

    public array $filters = [];
}
