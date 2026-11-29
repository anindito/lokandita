<?php

declare(strict_types=1);

namespace Tests\Support;

use Lokandita\Auth\Testing\Fixtures;
use Lokandita\Auth\Testing\Http;
use Lokandita\Auth\Testing\TestSchema;
use PHPUnit\Framework\TestCase;

/**
 * Dasar tes LokaKelas: HTTP sungguhan ke kontainer lokakelas-tes, yang membaca sesi dari
 * identity_test dan berbicara dengan auth-tes. Tidak ada mock (KONTRAK.md §12).
 */
abstract class KelasCase extends TestCase
{
    protected \mysqli $idn; // identity_test

    protected function setUp(): void
    {
        // Hanya skema *_test (dijaga TestSchema::connect).
        $this->idn = TestSchema::connect((string) getenv('TES_IDENTITY_DSN'));
    }

    /**
     * Pengguna dengan akses ke LokaKelas, kecuali 'apps' diganti lewat $over.
     *
     * @param array<string, mixed> $over
     *
     * @return array<string, mixed>
     */
    protected function user(string $peran, string $nama, array $over = []): array
    {
        return Fixtures::user($this->idn, $over + [
            'global_role' => $peran, 'nama' => $nama, 'mfa_enabled' => $peran === 'superadmin' ? 1 : 0,
            'apps' => ['portal', 'lokakelas'],
        ]);
    }

    /**
     * Klien yang sudah masuk sebagai $user (sesi dibuat langsung di identity_test).
     *
     * @param array<string, mixed> $user
     */
    protected function sebagai(array $user): Http
    {
        $http = new Http((string) getenv('APP_TES_URL'));
        $http->cookies['lokandita_sid'] = Fixtures::session($this->idn, (string) $user['id']);

        return $http;
    }

    protected function tamu(): Http
    {
        return new Http((string) getenv('APP_TES_URL'));
    }
}
